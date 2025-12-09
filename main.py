from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/greetings")
def saudacoes():
    return {"mensagem": "Hello World"}

# /calculadora?numero1=9&numero2=1
@app.get("/calculadora")
def calculadora(numero1: int, numero2: int):
    soma = numero1 + numero2
    return {"resultado": soma}

# (query)vai depois da ? ex.: /calcular/expert?operacao-soma&n1=1&n2=2
@app.get("/calculadora/expert")
def calculadora_expert(operacao: str, n1: int, n2: int):
    if operacao not in ["somar", "subtrair", "dividir", "multiplicar"]:
        return HTTPException(
            status_code=400,
            detail="Operação inválida. Opções disponíveis [somar/subtrair/multiplicar/dividir]"
        )

    if operacao == "somar":
        resultado = n1 + n2 
        return{
            "n1": n1,
            "n2": n2,
            "operacao:": operacao,
            "resultado": resultado
        }
    elif operacao == "subtrair":
        resultado = n1 - n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao:": operacao,
            "resultado": resultado
        }
    elif operacao == "dividir":
        resultado = n1 / n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao:": operacao,
            "resultado": resultado
        }
    elif operacao == "multiplicar":
        resultado = n1 * n2
        return{
            "n1": n1,
            "n2": n2,
            "operacao:": operacao,
            "resultado": resultado
        }


@app.get("/pessoa/nome-completo")
def nome_completo(nome: str, sobrenome: str):
    nome_completo = nome + " " + sobrenome
    return {"nomeCompleto": nome_completo}


@app.get("/pessoa/calcular-ano-nascimento")
def calcular_ano_nascimento(idade: int):
    calcular_idade = 2025 - idade
    return {"ano_nascimento": calcular_idade}


@app.get("/pessoa/imc")
def imc(peso: float, altura: float):
    resultado_imc = peso / (altura * altura)

    if resultado_imc < 18.5:
        classificacao = "Baixo peso"
    elif 18.5 <= resultado_imc <= 24.99:
        classificacao = "Normal"
    elif 25 <= resultado_imc <= 29.99:
        classificacao = "Sobrepeso"
    elif 30 <= resultado_imc <= 34.9:
        classificacao = "Obesidade grau I"
    elif 35 <= resultado_imc <= 39.9:
        classificacao = "Obesidade grau II"
    else:
        classificacao = "Obesidade grau III"

    return {
        "IMC": round(resultado_imc, 2),
        "classificacao": classificacao
    }


# fastapi dev main.py

#127.0.0.1/docs
#127.0.0.1/greetings