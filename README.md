# Solar panel condition check

Open this folder in VS Code, then in the terminal (Ctrl+`):

    cd backend
    python -m venv venv
    venv\Scripts\activate          (macOS/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000 in your browser. Do not open index.html directly or use Live Server.

If Windows blocks activation, run: Set-ExecutionPolicy -Scope Process RemoteSigned

####for running the project


PS C:\solar-app> cd backend   
PS C:\solar-app\backend> python -m venv venv
PS C:\solar-app\backend> cd venv 
PS C:\solar-app\backend\venv> cd Scripts
PS C:\solar-app\backend\venv\Scripts> .\activate
(venv) PS C:\solar-app\backend\venv\Scripts> cd ..
(venv) PS C:\solar-app\backend\venv> cd ..
(venv) PS C:\solar-app\backend> pip install -r requirements.txt 
Program 'pip.exe' failed to run: An Application Control policy has blocked this fileAt line:1 char:1
+ pip install -r requirements.txt
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~.
At line:1 char:1
+ pip install -r requirements.txt
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : ResourceUnavailable: (:) [], ApplicationFailedException
    + FullyQualifiedErrorId : NativeCommandFailed
 
(venv) PS C:\solar-app\backend> python app.py
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 594-391-067
