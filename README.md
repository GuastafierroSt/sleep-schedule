<p>
  <h1>🇬🇧 Sleep Schedule – Auto Shutdown Scheduler</h1>
  Sleep Schedule is a Windows desktop application that allows you to:

<ul>
  <li>Shut down the PC after a configurable number of minutes (one-time shutdown)</li>
  <li>Schedule one or more recurring automatic shutdowns (weekly scheduler)</li>
  <li>Create, edit, and delete schedules using the Windows Task Scheduler</li>
  <li>Store and manage all configurations locally through a JSON file</li>
</ul>

The goal is to provide a simple and intuitive tool with a modern dark-mode interface powered by  
<a href="https://customtkinter.tomschimansky.com/documentation/">CustomTkinter</a>.
</p>
<hr>

<p>
  <h1>✨ Main Features</h1>

  Sleep Schedule offers two core functionalities:

<ul>
  <li>
    <h2>🔌 Immediate Shutdown</h2>
    <p>You can set a timer to automatically shut down the computer within a range of 1 to 180 minutes.<br>
      The system asks for confirmation before executing the action, then triggers the shutdown through
      the Windows command <code>shutdown -s -t [seconds]</code>.
    </p>
  </li>
  <li>
    <h2>🗓️ Recurring Schedule Creation</h2>
    <p>Each schedule can be configured with:
      <ul>
        <li>Unique name</li>
        <li>Days of the week (collapsible multiselect)</li>
        <li>Time (hours and minutes)</li>
      </ul>
      Each schedule corresponds to a dedicated entry in the Windows Task Scheduler.
    </p>
  </li>
</ul>

</p>
<hr>

<p>
  <h1>🧩 Schedule Management (CRUD)</h1>

  In addition to creation, the app provides full management of existing schedules.  
  Inside the <b>Manage Schedules</b> section, you can:

  <ul>
    <li>View all saved schedules</li>
    <li>Edit an existing schedule</li>
    <li>Delete a schedule</li>
  </ul>

  Every operation is mirrored in the Windows <b>Task Scheduler</b>, ensuring full synchronization
  between the graphical interface and the system’s scheduled tasks.
</p>

<hr>

<p>
  <h1>🏗️ Project Architecture</h1>

  <p>The application is composed of several Python modules, each with a clear responsibility:</p>

  <pre>
sleep-schedule-app/
├── CTkCollapsibleMultiSelect.py     # Collapsible multiselect widget
├── CTkMultiSelect.py                # Additional multiselect components
├── launcher.py                      # App launcher with admin privileges
├── shutdown.py                      # Main graphical interface
├── schedule_manager.py              # CRUD logic and JSON persistence
├── windows_scheduler.py             # Integration with Windows Task Scheduler
│── schedules.json                           # Local schedule storage
│── icon.ico / icon-dark.ico                 # Application icons
│── build.bat                                # Build script for generating the .exe
│── /dist                                    # Folder containing the final executable
│── /build                                   # Temporary build files
│── /__pycache__                              # Python cache files
  </pre>
</p>

<hr>

<p>
  <h1>▶️ Running the Application (Development Mode)</h1>

  <ol>
    <li>Clone the repository from GitHub</li>
    <li>Install the required Python dependencies:
      <pre>pip install customtkinter CTkMessagebox</pre>
    </li>
    <li>Run the launcher (ensures administrator privileges):
      <pre>python launcher.py</pre>
    </li>
  </ol>

  <p><b>Note:</b> Always start the app through <code>launcher.py</code> to ensure the necessary
  permissions for creating, modifying, and deleting scheduled tasks.</p>
</p>

<hr>

<p>
  <h1>🔧 Requirements</h1>

  <p>The application requires the following:</p>

  <ul>
    <li>Windows 10 or Windows 11</li>
    <li>Python 3.12 – 3.14 installed</li>
    <li>Administrator privileges (required to interact with Task Scheduler)</li>
    <li>The following Python packages:
      <pre>pip install customtkinter CTkMessagebox</pre>
    </li>
  </ul>
</p>

<hr>

<p>
  <h1>🏗️ Building the .exe File</h1>

  <p>The application can be converted into a Windows executable using PyInstaller.  
  The process is fully automated through the <code>build.bat</code> script.</p>

  <p><b>To generate the .exe file:</b></p>
  <pre>build.bat</pre>

  <p>The final executable will be available at:</p>
  <pre>/dist/Sleep Schedule.exe</pre>

  <p>This standalone executable can be run on any Windows machine without installing Python.</p>
</p>

<hr>

<p>
  <h1>🔒 Administrator Privileges</h1>

  <p>
    The app must run with elevated permissions to:
  </p>
  <ul>
    <li>Create tasks in the Windows Task Scheduler</li>
    <li>Modify existing tasks</li>
    <li>Delete tasks</li>
  </ul>

  <p>
    The <code>launcher.py</code> script automatically checks for elevation and,
    if necessary, restarts the application with administrator rights.
  </p>
</p>


<p>
  <h1>🇮🇹 Sleep Schedule – Auto Shutdown Scheduler</h1>
  Sleep Schedule è un'applicazione desktop per Windows che permette di:

<ul>
  <li>Spegnere il PC dopo un numero configurabile di minuti (spegnimento una tantum)</li>
  <li>Programmare uno o più spegnimenti automatici ricorrenti (scheduler settimanale)</li>
  <li>Creare, modificare ed eliminare schedulazioni usando Task Scheduler di Windows</li>
  <li>Salvare e gestire localmente tutte le configurazioni tramite un file JSON</li>
</ul>

L’obiettivo è offrire un tool semplicee e intuitivo, il tutto utilizzando un’interfaccia moderna in dark mode grazie a <a href="https://customtkinter.tomschimansky.com/documentation/">CustomTkinter</a>
</p>
  <hr> 
<p>
  <h1>✨ Funzionalità principali</h1>
  
  Sleep Schedule è un'applicazione desktop per Windows che permette di:

<ul>
  <li>
    <h2>🔌 Spegnimento immediato</h2>
    <p>È possibile impostare un timer per lo spegnimento automatico scendo i minuti in un range da 1 a 180.<br>
      Il sistema chiede conferma all'utente dell'azione e poi dopo avvia lo spegnimento tramite il comando Windows <code>shutdown -s -t [secondi] </code>
    </p>
  </li>
  <li>
    <h2>🗓️ Creazione di Schedule ricorrenti</h2>
    <p>Ogni schedule può essere configurato con:
      <ul>
        <li>Nome (univoco)</li>
        <li>Giorni della settimana (selezione multipla collapsible)</li>
        <li>Orario (ore e minuti)</li>
      </ul>
    Ogni schedule corrisponde alla creazione di un elemento in Task Scheduler
    </p>
  </li>
</ul>

</p>
<hr>
<p>
  <h1>🧩 Gestione degli Schedule (CRUD)</h1>

  Oltre alla creazione, l’app consente la gestione completa degli schedule già presenti.  
  Nella sezione <b>Gestisci Schedule</b> è possibile:

  <ul>
    <li>Visualizzare tutti gli schedule presenti</li>
    <li>Modificare uno schedule esistente</li>
    <li>Eliminare uno schedule</li>
  </ul>

  Ogni operazione viene replicata anche all'interno del <b>Task Scheduler</b> di Windows, garantendo la sincronizzazione tra l’interfaccia grafica e le attività pianificate del sistema operativo.
</p>

<hr>

<p>
  <h1>🏗️ Architettura del progetto</h1>

  <p>La struttura dei file è composta da vari moduli Python, ognuno con una responsabilità chiara:</p>

  <pre>
sleep-schedule-app/
│── CTkCollapsibleMultiSelect.py     # Widget Multiselect collapsible
│── CTkMultiSelect.py                # Componenti multiselect aggiuntivi
│── launcher.py                      # Avvio dell'app con privilegi amministrativi
│── shutdown.py                      # Interfaccia grafica principale
│── schedule_manager.py              # Logica CRUD e salvataggio su JSON
│── windows_scheduler.py             # Integrazione con Task Scheduler di Windows
│── schedules.json                   # Archivio locale degli schedule
│── icon.ico / icon-dark.ico         # Icone del programma
│── build.bat                        # Script per la build del file .exe
│── /dist                            # Cartella contenente l'eseguibile finale
│── /__pycache__                     # File temporanei Python
  </pre>
</p>

<hr>

<p>
  <h1>▶️ Eseguire l'applicazione (modalità sviluppo)</h1>

  <ol>
    <li>Clonare il repository da GitHub</li>
    <li>Installare le dipendenze Python
      <pre>pip install customtkinter CTkMessagebox</pre>
    </li>
    <li>Eseguire il launcher (che garantisce i permessi amministrativi)
      <pre>python launcher.py</pre>
    </li>
  </ol>

  <p><b>Nota:</b> è importante avviare l'app tramite <code>launcher.py</code> per assicurarsi che vengano ottenuti i permessi necessari a creare e gestire task pianificati.</p>
</p>

<hr>

<p>
  <h1>🔧 Requisiti</h1>

  <p>Per eseguire l’applicazione sono necessari:</p>

  <ul>
    <li>Windows 10 o Windows 11</li>
    <li>Python 3.12 – 3.14 installato</li>
    <li>Permessi amministrativi (richiesti per interagire con Task Scheduler)</li>
    <li>I seguenti moduli Python:
      <pre>pip install customtkinter CTkMessagebox</pre>
    </li>
  </ul>
</p>

<hr>
<p>
  <h1>🏗️ Creazione del file .exe</h1>

  <p>L'applicazione può essere convertita in un eseguibile Windows tramite PyInstaller.  
  La procedura è già automatizzata attraverso il file <code>build.bat</code>.</p>

  <p><b>Per generare il file .exe:</b></p>
  <pre>build.bat</pre>

  <p>L’eseguibile finale sarà disponibile nel percorso:</p>
  <pre>/dist/Sleep Schedule.exe</pre>

  <p>Una volta generato, il programma può essere eseguito su qualsiasi PC Windows senza necessità di Python installato.</p>
</p>

<hr>

<p>
  <h1>🔒 Permessi amministrativi</h1>

  <p>
    Per funzionare correttamente, l’app deve:
  </p>
  <ul>
    <li>Creare task pianificati in Task Scheduler</li>
    <li>Modificare task esistenti</li>
    <li>Eliminare task</li>
  </ul>

  <p>
    Il file <code>launcher.py</code> si occupa di verificare i permessi e, se necessario,
    riavvia automaticamente l’applicazione in modalità amministratore.
  </p>
</p>
