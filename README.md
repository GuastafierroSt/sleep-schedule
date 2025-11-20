

<p>
  <h1>📘 Sleep Schedule – Auto Shutdown Scheduler</h1>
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

<hr>

<p>
  <h1>🧰 Funzionamento tecnico</h1>

  <p>L’app memorizza le configurazioni localmente nel file:</p>
  <pre>schedules.json</pre>

  <p>Ogni operazione CRUD viene eseguita in due livelli:</p>

  <ul>
    <li><b>Livello locale:</b> salvataggio su <code>schedules.json</code></li>
    <li><b>Livello di sistema:</b> creazione/modifica/cancellazione del Task Scheduler tramite PowerShell</li>
  </ul>
</p>
