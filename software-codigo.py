from tkinter import*
from tkinter import ttk
from PIL import ImageTk, Image
import webview
import tkinter.font as TkFont

tela = Tk()
tela.state('zoomed')
tela.title("Produto educacional") 


'Botões e componentes da tela principal:'

#imagem = ImageTk.PhotoImage(Image.open("IFALH2.png"))
#labelimagem= Label(tela, image=imagem, bg="#49f874")

#imagem2 = ImageTk.PhotoImage(Image.open("fisica3.png"))
#labelimagem2= Label(tela, image=imagem2, bg="#49f874")

tela.configure(bg="#49f874")
titulo = Label(tela, text="Software de simulações para o ensino de física", font= TkFont.Font(family="Fixedsys", size="25", weight="bold"), fg="black",bg="#49f874", height=5)
botao1 = Button(text="Simulações", width=25, height=2, font= TkFont.Font(family="Fixedsys", size="19"), bg="#3a0000",fg="white", command= lambda: simulacoes(1))
botao2 = Button(text="Sobre", width=25, height=2, font= TkFont.Font(family="Fixedsys", size="19"),bg="#4c0d0c",fg="white", command= lambda: definicoes(1))
botao4 = Button(text="Sair", width=25, height=2, bg="#6f2623",fg="white", font= TkFont.Font(family="Fixedsys", size="19"), command= lambda: sair(1))
sbtitle= Label(tela, text="Desenvolvido por Miquéias de M. dos Santos.", bg="#49f874", font= TkFont.Font(family="Fixedsys", size="9"),height=20 )

'Posicionamento dos botões da tela principal:'
#labelimagem.place(x=250, y=485)
#labelimagem2.place(x=80, y=20)
titulo.pack()
botao1.pack()
botao2.pack()
botao4.pack()
sbtitle.pack()


'Função do botão1(simulaçãoes):'

def simulacoes(a):
    if a==1:
        global tela3
        tela3=Tk()
        tela3.geometry("400x400")

        'Componentes da tela 3: '

        tela3.configure(bg="#4c0d0c")
        lista=["Fenda dupla","Int. de Michelson-Morley", "Oscilador harmônico acoplado"]
        lb=Label(tela3, text="Escolha a simulação", font=("Fixedsys", 25),bg="#4c0d0c", fg="white", width=50, height=3)
        lbx=Label(tela3, text="    ", font=("Fixedsys", 25),bg="#4c0d0c", fg="white", width=50, height=3)
        botaox= Button(tela3, text="Executar",bg="green",fg="white",width=20, height=2, font=("Fixedsys", 9), command= lambda: rodar(1) )
        cb=ttk.Combobox(tela3, values=lista, width=17, height=2, font=("Fixedsys", 19))
        cb.set("Fenda dupla")

        'Posicionamento dos componentes da tela 3: '

        lb.pack()
        cb.pack()
        lbx.pack()
        botaox.pack()
        'função do botao executar: '
        def rodar(r):
            if r==1:
                receber= cb.get()
                if receber == "Fenda dupla":
                    tela3.destroy()
                   
                    webview.create_window("Tela de simulações", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/TCC-finalteste")
                    webview.start()
                if receber == "Int. de Michelson-Morley":
                    tela3.destroy()
                    webview.create_window("Tela de simulações", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/MM-EXPERIMENT")
                    webview.start()
                if receber == "Oscilador harmônico acoplado":
                    tela3.destroy()
                    webview.create_window("Tela de simulações", "https://www.glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/OHSA2-CORRIGIDO")
                    webview.start()


        tela3.mainloop()
     
                
'Função do bota2:'

def definicoes(b):
    if b==1:
        tela2= Tk()
        tela2.title("Mais informações")
        tela2.state("zoomed")
        
        'Botões e componentes da tela 2:'
        tela2.configure(background="#49f874")
        titulo2 = Label(tela2, text="Informações adicionais", font=("Fixedsys", 25),bg="#49f874", fg="black", width=100, height=5)

        botao11 = Button(tela2, text="Fótons",bg="#3a0000",fg="white", width=25, height=2, font=("Fixedsys", 19), command=lambda: foton(1))
        botao22 = Button(tela2, text="Interferência", bg="#4c0d0c",fg="white",width=25, height=2, font=("Fixedsys", 19),command= lambda: int(1) )
        botao33 = Button(tela2, text= "Ondas",bg="#5d1a17",fg="white",width=25, height=2, font=("Fixedsys", 19), command= lambda: ondas(1))
        botao44 = Button(tela2, text="Voltar",bg="#6f2623",fg="white", width=25, height=2, font=("Fixedsys", 19), command= lambda: voltar(1))
        botao66 = Button(tela2, text="Thomas Young", bg="#3a0000",fg="white",width=25, height=2, font=("Fixedsys", 19), command=lambda: bio(1))
        botao88 = Button(tela2, text="Padrão de difração", bg="#4c0d0c",fg="white",width=25, height=2, font=("Fixedsys", 19), command=lambda: dif(1))
        botao99 = Button(tela2, text="Partícula", bg="#5d1a17",fg="white",width=25, height=2, font=("Fixedsys", 19),command=lambda: part(1) )
        sbtitle2= Label(tela2, text="Desenvolvido por Miquéias de M. dos Santos.", bg="#49f874", font=("Fixedsys", 9))
        
        'Posicionamento dos botões da tela 2:'
        titulo2.place(x=-230, y=0)
        botao11.place(x=300, y=205)
        botao22.place(x=300, y=300)
        botao33.place(x=300, y=395)

        botao44.place(x=560, y=520)

        botao66.place(x=800, y=205)
        botao88.place(x=800, y=300)
        botao99.place(x=800, y=395)
        sbtitle2.place(x=590, y=640)       
        
        'funçao do botao fóton:'
        def foton(f):
            if f==1: 
                webview.create_window("Fótons", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/F%C3%B3ton")
                webview.start()
    
        def voltar(v):
            if v==1:
                tela2.destroy()
        
        def int(w):
            if w==1:
                webview.create_window("Interferência", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/F%C3%B3ton")
                webview.start()
        def ondas(h):
            if h==1:
               webview.create_window("Ondas", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/F%C3%B3ton")
               webview.start()
        def bio(i):
            if i==1:
                webview.create_window("Thomas Young", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/F%C3%B3ton")
                webview.start()
        def dif(j):
            if j==1:
                webview.create_window("Padrão de difração", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/F%C3%B3ton")
                webview.start()
        def part(k):
            if k==1:
                webview.create_window("Partícula", "https://glowscript.org/#/user/miqueiasmendonca9/folder/MyPrograms/program/F%C3%B3ton")
                webview.start()

        tela2.mainloop()
        
        

'função do botão sair: '

def sair(s):    
    if s==1:
        tela.destroy()
        
tela.mainloop()
