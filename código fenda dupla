Web VPython 3.2

from vpython import *

#variaveis globais
global luz
global tm
global p
global p2
global anteparo7


scene = canvas(title="", align='left', width=800, height=650, background=color.gray(0.1))
scene.center = vector(10, 0, 0) 

#objetos da simulação
scene.background = color.gray(0.1)
fonte = cylinder(pos=vector(-10,2,1), axis=vector(2,0,0), radius=1, size=vec(1,1,1), color= color.white)
luz = sphere(pos=vector(-10,2,1), radius= 0.1, color= color.yellow, velocity=vec(0,10,0), make_trail=True, opacity=0.3)
T2 = text(text='Emissor de fótons',align='center', color=color.hsv_to_rgb(vec(0.5,1,1)), pos=vector(-10,5,1), billboard= False)

anteparo2 = box(pos=vector(10,5.5,1), size=vec(0.5,3,9), color= color.blue)
anteparo7 = box(pos=vector(10,2,-3), size=vec(0.5,10,6.7), color= color.blue)
anteparo6 = box(pos=vector(10,-1.5,1), size=vec(0.5,3,9), color= color.blue)
anteparo5 = box(pos=vector(10,2,5), size=vec(0.5,10,6.7), color= color.blue)
anteparo4 = box(pos=vector(10,2,1), size=vec(0.5,10,0.3), color= color.blue)
anteparo3 = box(pos=vector(22,2,1), size=vec(0.5,10,20), color= color.blue)

#anteparo = box(pos=vector(1,2,5), size=vec(0.5,10,7.7), color= color.white)
#anteparo = box(pos=vector(1,2,-3), size=vec(0.5,10,7.7), color= color.white)
#anteparo = box(pos=vector(1,5.5,1), size=vec(0.5,3,9), color= color.white)
#anteparo = box(pos=vector(1,-1.5,1), size=vec(0.5,3,9), color= color.white)

p=-10
p2=10


#funcionalidade do botão de iniciar e pausae
iniciar= False

def ligar(o):
    global iniciar    
    if iniciar:
        o.text= "Iniciar"
      
    else:
        o.text = "Pausar"
    iniciar = not iniciar


#botões de visualizar os efeitos
def visualizar():
    global visualizar

    anteparo3.size.x= 0.7  
     
def anteparo1():
        cone(pos=vector(22,2,-1),axis=vector(-12,0,0),radius=4, color= color.yellow, opacity=0.0)
        cone(pos=vector(22,2,3),axis=vector(-12,0,0),radius=4, color= color.yellow, opacity=0.0)
                
                
def visualizar2():
    global visualizar2
    anteparo3.size.x= 0.5
    

def anteparo12():
        cone(pos=vector(22,2,-1),axis=vector(-12,0,0),radius=4, color= color.yellow, opacity=0.1)
        cone(pos=vector(22,2,3),axis=vector(-12,0,0),radius=4, color= color.yellow, opacity=0.1)



#função do botão do graficoo

def graf():
    #b= (pi*4*2.5*sin(x))/2*0.5
    global f1
    
    
    f1 = gcurve(color=color.blue, fast= False)
    #f2 = gcurve(color=color.blue)
    for x in arange(p, p2, 0.0001):
        f1.plot(x,1*(sin(x)**2/x**2))
        # gcurve   
        
def graf2():
    #b= (pi*4*2.5*sin(x))/2*0.5
    global f2
    L= 0.8
    
    f2 = gcurve(color=color.green, fast= False)
    #f2 = gcurve(color=color.blue)
    for x in arange(p, p2, 0.0001):
        f2.plot(x,1*((cos(pi*x/(L))**2)))
            
def graf3():
    #b= (pi*4*2.5*sin(x))/2*0.5
    global f3
    L= 0.8
    
 
    f3 = gcurve(color=color.red, fast= False)
    #f2 = gcurve(color=color.blue)
    for x in arange(p, p2, 0.0001):
        f3.plot(x,1*((((sin(x))**2/(x**2))*((cos(pi*4*tm*sin(x)/(L)))**2))))
        #f3.plot(x,1*(((sin(a*x))**2/(x**2))*((cos(pi*4*0.3*sin(x)/(L)))**2)))
        #f3.plot(x,1*(((sin(a*x))**2/(x**2))*((cos(pi*4*0.3*sin(x)/(L)))**2)))
        #f2.plot(x,1*(sin(a*x)**2/x**2)) # gcurve   

#funções para apagar as curvas
def dell1():
    f1.delete()

def dell2():
    f2.delete()
    
def dell3():
    f3.delete()
        
def dell():
    f1.delete()
    f2.delete()
    f3.delete()


#botao deslizante (limite numerico dele)
tm=0.3

#função do botão deslizante
def S(s):
    global tm
    tm= s.value
    print(s.value)


# estilo css para botões e textos (meio paia, dá pra melhorar -- lembrar de colorir os botoes)
scene.append_to_caption("""
<style>
    .panel { 
        font-family: 'Segoe UI', sans-serif; 
        color: #333; 
        padding: 0px;            
        margin-top: -30px;      
    }
    .section-title { 
        font-weight: bold; 
        color: #2c3e50; 
        margin-top: 0px;         
        border-bottom: 1px solid #ccc; 
    }
    
    button {
        background-color: #00FF00
        border: 1px solid #ccc;
        border-radius: 8px;
        padding: 5px 10px;
        cursor: pointer;
    }
    ...
</style>
<div class='panel'>""") 


#painel lateral

# botao iniciar
scene.append_to_caption("<div class='section-title'>Controle Principal</div>")
button(text="INICIAR SIMULAÇÃO", bind=ligar, color=color.green, textcolor=color.black)
scene.append_to_caption("\n")

# aatalhos
scene.append_to_caption(f"""
<p class='obs-text'>
    <b>OBS:</b> Ajuste a distância das fendas antes de iniciar.<br>
    <b>Atalhos:</b> Ctrl+R para reiniciar.
</p>
""")

# ajuste de Fendas
scene.append_to_caption("<div class='section-title'>Configurações</div>")
scene.append_to_caption("Distância das fendas: ")
slider(bind=S, min=0.3, max=0.8, value=0.5)
scene.append_to_caption("\n\n")

# visualização
scene.append_to_caption("<div class='section-title'>Modos de Visualização</div>")
scene.append_to_caption("<table>")

# difração
scene.append_to_caption("<tr><td>")
button(text="Sem Difração", bind=visualizar)
scene.append_to_caption("</td><td>")
button(text="Com Difração", bind=visualizar2)
scene.append_to_caption("</td></tr>")

# efeitos
scene.append_to_caption("<tr><td>")
button(text="Sem Efeito", bind=anteparo1)
scene.append_to_caption("</td><td>")
button(text="Com Efeito", bind=anteparo12)
scene.append_to_caption("</td></tr>")
scene.append_to_caption("</table>")
scene.append_to_caption("\n\n")

# gráficos 
scene.append_to_caption("<div class='section-title'>Gráficos e Análise</div>")
scene.append_to_caption("<table>")

# gráfico interferência
scene.append_to_caption("<tr><td>")
button(text="Gráfico: Interferência", bind=graf2, color=vector(0.2,0.6,1), textcolor=color.black)
scene.append_to_caption("</td><td>")
button(text="Limpar", bind=dell2)
scene.append_to_caption("</td></tr>")
scene.append_to_caption("\n\n")

# gráfico difração
scene.append_to_caption("<tr><td>")
button(text="Gráfico: Difração", bind=graf, color=vector(0.2,0.6,1), textcolor=color.black)
scene.append_to_caption("</td><td>")
button(text="Limpar", bind=dell1)
scene.append_to_caption("</td></tr>")
scene.append_to_caption("\n\n")

# gráfico ambos
scene.append_to_caption("<tr><td>")
button(text="Gráfico: Ambos", bind=graf3, color=vector(0.4,0.4,0.8), textcolor=color.black)
scene.append_to_caption("</td><td>")
button(text="Limpar", bind=dell3)
scene.append_to_caption("</td></tr>")
scene.append_to_caption("\n\n")

scene.append_to_caption("</table>")

# Botão Final de Reset
scene.append_to_caption("<br>")
button(text="LIMPAR TODOS OS GRÁFICOS", bind=dell, color=color.red, textcolor=color.black)

scene.append_to_caption("</div>")


#animação da simulação e seus parametros
v= 0.5
t=0
dt=0.1


#listas para cada padrão
padrao1 = []
padrao2 = []
padrao3 = []
padrao4 = []


#preenchimento do padrão

padrao1.append(ellipsoid(pos=vector(22,2,5),length=0.6, height=10, width=1, color= color.yellow, opacity=0.5, visible=False))
padrao1.append(ellipsoid(pos=vector(22,2,1),length=0.6, height=10, width=1, color= color.yellow), visible=False)
padrao1.append(ellipsoid(pos=vector(22,2,-3),length=0.6, height=10, width=1, color= color.yellow, opacity=0.5, visible=False))
            
padrao2.append(ellipsoid(pos=vector(22,2,5),length=0.6, height=10, width=1, color= color.yellow, opacity=0.5, visible=False))
padrao2.append(ellipsoid(pos=vector(22,2,1),length=0.6, height=10, width=1, color= color.yellow, visible=False))
padrao2.append(ellipsoid(pos=vector(22,2,-3),length=0.6, height=10, width=1, color= color.yellow, opacity=0.5, visible=False))
padrao2.append(ellipsoid(pos=vector(22,2,9),length=0.6, height=10, width=1, color= color.yellow, opacity=0.4), visible=False)
padrao2.append(ellipsoid(pos=vector(22,2,-7),length=0.6, height=10, width=1, color= color.yellow, opacity=0.4, visible=False))


padrao3.append(ellipsoid(pos=vector(22,2,5),length=0.6, height=10, width=1, color= color.yellow, opacity=0.4, visible=False))
padrao3.append(ellipsoid(pos=vector(22,2,1),length=0.6, height=10, width=1, color= color.yellow), visible=False)
padrao3.append(ellipsoid(pos=vector(22,2,-3),length=0.6, height=10, width=1, color= color.yellow, opacity=0.4), visible=False)
padrao3.append(ellipsoid(pos=vector(22,2,9),length=0.6, height=10, width=1, color= color.yellow, opacity=0.2), visible=False)
padrao3.append(ellipsoid(pos=vector(22,2,-7),length=0.6, height=10, width=1, color= color.yellow, opacity=0.2), visible=False)
padrao3.append(ellipsoid(pos=vector(22,2,3),length=0.6, height=10, width=1, color= color.yellow, opacity=0.95), visible=False)
padrao3.append(ellipsoid(pos=vector(22,2,-1),length=0.6, height=10, width=1, color= color.yellow, opacity=0.95), visible=False)

#efeito da difração
padrao4.append(cone(pos=vector(22,2,-1),axis=vector(-12,0,0),radius=4, color= color.yellow, opacity=0.1))
padrao4.append(cone(pos=vector(22,2,3),axis=vector(-12,0,0),radius=4, color= color.yellow, opacity=0.1))

# função para esconder tudo
def esconder_todos():
    for obj in padrao1 + padrao2 + padrao3:
        obj.visible = False
        
ja_mostrou = False


# função para atualizar o padrao
def atualizar_anteparo(pp1, pp2, pp3, pp4):
    for obj in padrao1: obj.visible = pp1
    for obj in padrao2: obj.visible = pp2
    for obj in padrao3: obj.visible = pp3
    for obj in padrao4: obj.visible = pp4
    
    
while True:
    rate(100)
    anteparo4.size.z = tm
    
    if luz.pos.x < anteparo4.pos.x:
        atualizar_anteparo(False, False, False)

        if iniciar:
            luz.pos.x = luz.pos.x + v*dt
            t = t + dt

    # depois que a luz passa pela fenda
    else:
        v = 0 # para a luz
        
        if 0.1 <= tm < 0.5:
            atualizar_anteparo(True, False, False, True)
            p=-5
            p2=5
        elif 0.5 <= tm < 0.7:
            atualizar_anteparo(False, True, False, True)
            p=-10
            p2=10
        elif tm >= 0.7:
            atualizar_anteparo(False, False, True, True)
            
            
