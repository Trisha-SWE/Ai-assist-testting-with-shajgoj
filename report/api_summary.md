# VAmPI API recovery result

On 4 December 2026, GET http://127.0.0.1:5000/ returned HTTP 200 with application/json and passed all four assertions. The measured request elapsed time was 27.195 ms. The JSON identified VAmPI and reported vulnerable = 0. Exit code was 0. The earlier WinError 10013 archive remains intact.

The service used native Python 3.11.18, official VAmPI revision f16052dce83f05847133ec98f01c5193a41de7d8 and its upstream requirements. A local-only import reorder resolved a circular import. The launcher started the Flask app with host 127.0.0.1, port 5000, debug and reloader off, and upstream vulnerable mode set to 0. Netstat confirmed a listener on 127.0.0.1 only. This is a separate academic laboratory. Instructor acceptance remains undocumented.

[Recovery API archive](../results/LOCAL-API/RECOVERY-RUN-01/result.json) · [Historical blocked attempt](../results/LOCAL-API/result.json)
