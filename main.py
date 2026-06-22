from fastapi import FastAPI


app = FastAPI(
    title="WalletControl API"
)



@app.get("/")
def inicio():

    return {
        "mensaje":"WalletControl API funcionando"
    }



@app.post("/analizar")
def analizar(datos:dict):


    ingresos = datos["ingresos"]

    gastos = datos["gastos"]


    saldo = ingresos - gastos


    ahorro = (saldo / ingresos) * 100



    if ahorro >= 50:

        estado = "Excelente ahorro"

    elif ahorro >= 20:

        estado = "Buen manejo financiero"

    else:

        estado = "Debes controlar tus gastos"



    return {

        "saldo": saldo,

        "porcentajeAhorro": ahorro,

        "estado": estado

    }