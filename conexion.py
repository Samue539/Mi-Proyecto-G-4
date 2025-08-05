import subprocess
import uno
import time

def iniciar_libreoffice():
    comando = [
        "soffice",
        "--accept=socket,host=localhost,port=2002;urp;",
        "--nologo",
        "--headless",
        "--nofirststartwizard"
    ]
    subprocess.Popen(comando)
    time.sleep(5)  # Espera para que LibreOffice arranque

def conectar_libreoffice():
    try:
        iniciar_libreoffice()
        localContext = uno.getComponentContext()
        resolver = localContext.ServiceManager.createInstanceWithContext(
            "com.sun.star.bridge.UnoUrlResolver", localContext)
        context = resolver.resolve(
            "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext")
        desktop = context.ServiceManager.createInstanceWithContext(
            "com.sun.star.frame.Desktop", context)
        print("✅ Base de datos conectada correctamente.")
        return context, desktop
    except Exception as e:
        print(f"❌ Error al conectar con LibreOffice: {e}")
        return None, None

def abrir_base_de_datos(desktop, ruta_base):
    try:
        url = uno.systemPathToFileUrl(ruta_base)
        document = desktop.loadComponentFromURL(url, "_blank", 0, ())
        print("📂 Base de datos abierta correctamente.")
        return document
    except Exception as e:
        print(f"❌ Error al abrir la base de datos: {e}")
        return None