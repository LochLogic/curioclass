' Runs a lane wrapper with no window: wscript.exe //B //Nologo hidden.vbs <wrapper.cmd> <args...>
Dim a, i, cmd
Set a = WScript.Arguments
cmd = "cmd.exe /c """ & a(0) & """"
For i = 1 To a.Count - 1
  cmd = cmd & " " & a(i)
Next
CreateObject("WScript.Shell").Run cmd, 0, True
