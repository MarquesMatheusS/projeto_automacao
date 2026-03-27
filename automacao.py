import pyautogui
import pandas as pd
import time

# Pausa na execução d código
pyautogui.PAUSE = 0.5

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Abrir o navegador (Chrome)
pyautogui.press("win")
pyautogui.write("Chrome")
pyautogui.press("enter")

# Entrar no link
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3) # Tempo usado para execução do código (Carregar o link)

# Preencher email e senha
pyautogui.click(x=685, y=451) # clicar no campo de email
pyautogui.write("matheusmarques@gmail.com")
pyautogui.press("tab") # passar pro próximo campo
pyautogui.write("senha")
pyautogui.click(x=955, y=638) # clicar em login
time.sleep(3)

# Importar a base de produtos para cadastrar
tabela = pd.read_csv("produtos.csv")
print(tabela)

# Cadastrar produto
for linha in tabela.index:
    pyautogui.click(x=653, y=294) # clicar no campo de código

    codigo = tabela.loc[linha, "codigo"] # Pegar da tabela o valor do campo que a gente quer preencher

    pyautogui.str((codigo)) # Preencher o campo
    pyautogui.press("tab") # Passar para outro campo

    # Preencher formulário

    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # clicar em enviar
    
    pyautogui.scroll(5000) # dar scroll pra cima (retornar pro inicio da tela)