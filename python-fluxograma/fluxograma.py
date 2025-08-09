

def colocar_agua_para_ferver():
    print("Colocando água para ferver...")
    return "água fervida"

def colocar_po_no_filtro():
    print("Colocando o pó de café no filtro...")
    return "pó no filtro"

def despejar_agua_sobre_po(agua, po):
    if agua == "água fervida" and po == "pó no filtro":
        print("Despejando a água fervida sobre o pó de café...")
        return "café coando"
    else:
        print("Erro: água ou pó não preparados corretamente!")
        return None

def esperar_coar(cafe):
    if cafe == "café coando":
        print("Esperando o café coar...")
        return "café pronto"
    else:
        print("Erro: café não está coando!")
        return None

def servir_cafe(cafe):
    if cafe == "café pronto":
        print("Servindo o café! ☕")
    else:
        print("Erro: café não está pronto para servir!")

def fazer_cafe():
    agua = colocar_agua_para_ferver()
    po = colocar_po_no_filtro()
    cafe_coando = despejar_agua_sobre_po(agua, po)
    cafe_pronto = esperar_coar(cafe_coando)
    servir_cafe(cafe_pronto)

if __name__ == "__main__":
    fazer_cafe()
