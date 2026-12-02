import { describe, expect, it } from 'vitest';
import {
  REDUCED_MOTION_KEY,
  readSavedMotionPreference,
  resolveReducedMotion,
  saveMotionPreference,
  subscribeDeviceReducedMotion,
  type MatchMediaFn,
  type StorageLike,
} from '../../src/sim/motion.ts';
import { createInitialShipState } from '../../src/sim/flight.ts';
import { createInitialJourney, startJump, stepJump } from '../../src/sim/journey.ts';
import { getNearbyStars, starDistanceLY } from '../../src/sim/galaxy.ts';

function makeMemoryStorage(): StorageLike {
  const map = new Map<string, string>();
  return {
    getItem: (k) => map.get(k) ?? null,
    setItem: (k, v) => {
      map.set(k, v);
    },
  };
}

function makeMatchMedia(initialMatches: boolean): {
  matchMedia: MatchMediaFn;
  trigger(matches: boolean): void;
} {
  let matches = initialMatches;
  const listeners = new Set<(ev: { matches: boolean }) => void>();
  return {
    matchMedia: () => ({
      get matches() {
        return matches;
      },
      addEventListener(_type, fn) {
        listeners.add(fn);
      },
      removeEventListener(_type, fn) {
        listeners.delete(fn);
      },
    }),
    trigger(next: boolean) {
      matches = next;
      for (const fn of listeners) fn({ matches: next });
    },
  };
}

describe('reduced motion preference', () => {
  it('follows the device prefers-reduced-motion setting by default', () => {
    const storage = makeMemoryStorage();
    expect(readSavedMotionPreference(storage)).toBe('auto');
    expect(resolveReducedMotion(storage, makeMatchMedia(true).matchMedia)).toBe(true);
    expect(resolveReducedMotion(storage, makeMatchMedia(false).matchMedia)).toBe(false);
  });

  it('remembers explicit player overrides in either direction', () => {
    const storage = makeMemoryStorage();
    const deviceOff = makeMatchMedia(false).matchMedia;
    const deviceOn = makeMatchMedia(true).matchMedia;

    saveMotionPreference('reduced', storage);
    expect(storage.getItem(REDUCED_MOTION_KEY)).toBe('reduced');
    expect(resolveReducedMotion(storage, deviceOff)).toBe(true);

    saveMotionPreference('full', storage);
    expect(storage.getItem(REDUCED_MOTION_KEY)).toBe('full');
    expect(resolveReducedMotion(storage, deviceOn)).toBe(false);
  });

  it('tracks live device preference changes only when no manual override is saved', () => {
    const storage = makeMemoryStorage();
    const mm = makeMatchMedia(false);
    const seen: boolean[] = [];

    const unsub = subscribeDeviceReducedMotion((v) => seen.push(v), storage, mm.matchMedia);
    mm.trigger(true);
    expect(seen).toEqual([true]);

    saveMotionPreference('full', storage);
    mm.trigger(false);
    mm.trigger(true);
    expect(seen).toEqual([true]);

    unsub();
  });

  it('uses a shorter calm fade duration during hyperspace jumps when reduced motion is on', () => {
    const journey = createInitialJourney(424242);
    const nearby = getNearbyStars(journey.galaxySeed, journey.currentStar, journey.jumpRangeLY);
    const neighbor = nearby.find(
      (s) => s.id !== journey.currentStar.id && starDistanceLY(journey.currentStar, s) <= journey.jumpRangeLY,
    )!;
    const ship = createInitialShipState();
    ship.solarCharge = 100;

    expect(startJump(journey, ship, neighbor).ok).toBe(true);
    const mid = stepJump(journey, 0.35, true);
    expect(mid.arrivedSystem).toBeNull();
    expect(journey.jumpProgress).toBeGreaterThan(0.45);

    const end = stepJump(journey, 0.4, true);
    expect(end.arrivedSystem).not.toBeNull();
    expect(journey.jumpPhase).toBe('idle');
  });
});
