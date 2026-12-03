# Environment

Windows NT 10.0.26300.0, Python 3.13.2, pip 26.1.2, Playwright 1.65.2, Behave 1.3.3 and Git 2.56.0.windows.2 were observed in the shell. A virtual environment was created with access to the installed Playwright and Behave packages. Installed Edge and Chrome executables are available. Locust was absent from the inspected Python environment.

The configured Shajgoj GitHub remote was verified through the connector. Connector access is read-only and Git CLI DNS resolution failed. Local Git metadata is read-only under the workspace policy.

## Recovery environment

Approved Git CLI execution restored network and Git write access. An approved host-side curl initially returned connection refused when no service listened, unlike the historical sandbox WinError 10013. The first native VAmPI launch then failed on a circular import. The private lab moved its config import after initialization of the upstream flags and started a loopback-only Flask launcher. The response verified Werkzeug 2.2.3, Python 3.11.18 and secure-mode flag 0.

VAmPI source revision f16052dce83f05847133ec98f01c5193a41de7d8 and its pinned dependencies were isolated under output/recovery. Locust 2.48.0 was installed in the workspace venv. ZAP portable 2.17.1 used existing Java JDK 23, a loopback binding, and ephemeral API credentials. Live Playwright evidence records Chrome 158.0.8127.89.
