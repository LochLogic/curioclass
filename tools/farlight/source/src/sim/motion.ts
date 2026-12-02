export const REDUCED_MOTION_KEY = 'farlight_reduced_motion_v1';

export type MotionPreference = 'auto' | 'reduced' | 'full';

export interface StorageLike {
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
}

export interface MediaQueryLike {
  matches: boolean;
  addEventListener?(type: 'change', listener: (ev: { matches: boolean }) => void): void;
  removeEventListener?(type: 'change', listener: (ev: { matches: boolean }) => void): void;
}

export type MatchMediaFn = (query: string) => MediaQueryLike;

function defaultStorage(): StorageLike | null {
  try {
    return typeof window !== 'undefined' ? window.localStorage : null;
  } catch {
    return null;
  }
}

function defaultMatchMedia(): MatchMediaFn | null {
  if (typeof window === 'undefined' || typeof window.matchMedia !== 'function') {
    return null;
  }
  return (q) => window.matchMedia(q);
}

export function readSavedMotionPreference(storage: StorageLike | null = defaultStorage()): MotionPreference {
  try {
    const raw = storage?.getItem(REDUCED_MOTION_KEY);
    if (raw === 'reduced' || raw === 'full') return raw;
  } catch {
    // Ignore restricted storage environments
  }
  return 'auto';
}

export function saveMotionPreference(
  pref: 'reduced' | 'full',
  storage: StorageLike | null = defaultStorage(),
): void {
  try {
    storage?.setItem(REDUCED_MOTION_KEY, pref);
  } catch {
    // Ignore restricted storage environments
  }
}

export function devicePrefersReducedMotion(matchMedia: MatchMediaFn | null = defaultMatchMedia()): boolean {
  try {
    return Boolean(matchMedia?.('(prefers-reduced-motion: reduce)').matches);
  } catch {
    return false;
  }
}

export function resolveReducedMotion(
  storage: StorageLike | null = defaultStorage(),
  matchMedia: MatchMediaFn | null = defaultMatchMedia(),
): boolean {
  const saved = readSavedMotionPreference(storage);
  if (saved === 'reduced') return true;
  if (saved === 'full') return false;
  return devicePrefersReducedMotion(matchMedia);
}

export function subscribeDeviceReducedMotion(
  onChange: (reduced: boolean) => void,
  storage: StorageLike | null = defaultStorage(),
  matchMedia: MatchMediaFn | null = defaultMatchMedia(),
): () => void {
  try {
    const mq = matchMedia?.('(prefers-reduced-motion: reduce)');
    if (!mq?.addEventListener) return () => {};
    const handler = (ev: { matches: boolean }) => {
      if (readSavedMotionPreference(storage) === 'auto') {
        onChange(Boolean(ev.matches));
      }
    };
    mq.addEventListener('change', handler);
    return () => mq.removeEventListener?.('change', handler);
  } catch {
    return () => {};
  }
}
