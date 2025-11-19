import sys
import os
import ctypes

# Se NON abbiamo privilegi admin, rilancia il programma con privilegi elevati
def run_as_admin():
    if ctypes.windll.shell32.IsUserAnAdmin():
        return True

    # Rilancia se stesso come amministratore
    script = os.path.abspath("shutdown.py")
    params = " ".join([script] + sys.argv[1:])
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)
    return False

if __name__ == "__main__":
    if run_as_admin():
        # Ora siamo admin: esegui la vera app
        from shutdown import main
        main()
