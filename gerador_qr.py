import qrcode as qr

while True:

    print("1 - Gerar Qr")
    print("2 - Sair")

    escolha = input("Escolha uma das opções: ")

    try:
        escolha = int(escolha)
    except ValueError:
        print("Somente 1 ou 2\n")
        continue

    if escolha == 1:

        print("É obrigatório ter o .png no final\n")

        url = input("Link do site: ")
        nome_do_arquivo_qr = input("Qual o nome que você deseja salvar?: ")

        qr_gerador = qr.QRCode(
            version=1,
            error_correction=qr.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )

        qr_gerador.add_data(url)
        qr_gerador.make(fit=True)

        img = qr_gerador.make_image()
        img.save(nome_do_arquivo_qr)

        print(f"QR Code salvo como {nome_do_arquivo_qr}!\n")

    elif escolha == 2:
        print("Saindo...")
        break

    else:
        print("Somente 1 ou 2\n")
        continue