# 1. Credenciales de conexión 
URL = "https://dsnjmcreabhftnueksil.supabase.co"
KEY = "sb_publishable_ewscaOoQ4aGVoGt-cL9Nbw_poDgCgVy"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS ===")
correo = input("Ingresa tu correo electrónico: ")
contrasena = input("Crea una contraseña (mínimo 6 caracteres): ")

# 2. Registro y envío automático de correo de verificación
try:
    respuesta = supabase.auth.sign_up({
    "email": correo,
    "password": contrasena
    })
    print("\n¡Registro exitoso!")
    print("Se ha enviado un correo de verificación a:", correo)
    print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrió un error al registrar:", error)
