
arroba = False
dominio = False

for letra in "nicolas.programadorgmail.com":
    if(letra == "@" or letra == "."):
        arroba = True
        dominio = True

if (arroba and dominio):
    print("El correo es correcto")
else:
    print("EL correo es incorrecto")