import tkinter as tk
from tkinter import ttk,messagebox,filedialog,colorchooser
import json,re
DIVI_VERSION="4.27.4"
TEMAS={"Luxury Dark":{"color_fondo":"#050505","color_acento":"#d6af41","color_texto":"#ffffff","color_texto_secundario":"#aaaaaa","color_tarjeta":"rgba(255,255,255,0.04)","fuente_titulo":"Montserrat|900|||||||","fuente_parrafo":"Open Sans|300|||||||","h1_size":"64px","h2_size":"36px","h3_size":"22px","p_size":"18px","padding_seccion":"90px|0px|90px|0px|false|false","parallax":"on","animacion":"fade","glassmorphism":True,"border_radius":"on|16px|16px|16px|16px","background_layout":"dark"},"Medical Clean":{"color_fondo":"#ffffff","color_acento":"#0077b6","color_texto":"#1a1a2e","color_texto_secundario":"#555555","color_tarjeta":"#f0f8ff","fuente_titulo":"Raleway|600|||||||","fuente_parrafo":"Lato|400|||||||","h1_size":"52px","h2_size":"32px","h3_size":"20px","p_size":"17px","padding_seccion":"80px|0px|80px|0px|false|false","parallax":"off","animacion":"slide","glassmorphism":False,"border_radius":"on|10px|10px|10px|10px","background_layout":"light"},"Bold Sport":{"color_fondo":"#0d0d0d","color_acento":"#e63946","color_texto":"#ffffff","color_texto_secundario":"#cccccc","color_tarjeta":"#1a1a1a","fuente_titulo":"Oswald|700|||||||","fuente_parrafo":"Roboto|400|||||||","h1_size":"72px","h2_size":"42px","h3_size":"24px","p_size":"18px","padding_seccion":"70px|0px|70px|0px|false|false","parallax":"on","animacion":"zoom","glassmorphism":False,"border_radius":"on|4px|4px|4px|4px","background_layout":"dark"},"Corporate Minimal":{"color_fondo":"#f8f8f8","color_acento":"#1d1d1d","color_texto":"#111111","color_texto_secundario":"#666666","color_tarjeta":"#ffffff","fuente_titulo":"Playfair Display|700|||||||","fuente_parrafo":"Source Sans Pro|400|||||||","h1_size":"56px","h2_size":"34px","h3_size":"20px","p_size":"17px","padding_seccion":"100px|0px|100px|0px|false|false","parallax":"off","animacion":"fade","glassmorphism":False,"border_radius":"on|4px|4px|4px|4px","background_layout":"light"},"Warm Local":{"color_fondo":"#fdf6ec","color_acento":"#c8a84b","color_texto":"#2c1810","color_texto_secundario":"#6b4c3b","color_tarjeta":"#ffffff","fuente_titulo":"Cormorant Garamond|700|||||||","fuente_parrafo":"Lato|400|||||||","h1_size":"60px","h2_size":"38px","h3_size":"22px","p_size":"18px","padding_seccion":"85px|0px|85px|0px|false|false","parallax":"on","animacion":"fade","glassmorphism":False,"border_radius":"on|8px|8px|8px|8px","background_layout":"light"},"Tech Startup":{"color_fondo":"#0f0f23","color_acento":"#7c3aed","color_texto":"#ffffff","color_texto_secundario":"#a0a0b0","color_tarjeta":"rgba(124,58,237,0.08)","fuente_titulo":"Inter|800|||||||","fuente_parrafo":"Inter|400|||||||","h1_size":"64px","h2_size":"40px","h3_size":"22px","p_size":"18px","padding_seccion":"80px|0px|80px|0px|false|false","parallax":"on","animacion":"slide","glassmorphism":True,"border_radius":"on|20px|20px|20px|20px","background_layout":"dark"}}
class DiviGeneratorPro:
 def __init__(self,root):
  self.root=root;self.root.title("Generador Divi PRO");self.root.geometry("960x840");self.root.configure(bg="#1e1e1e")
  self.tema_actual=list(TEMAS.values())[0];self.entries_imagenes={};self.setup_ui();self.actualizar_preview()
 def props_a_sc(self,props):
  ig={"_builder_version","content","button_text","title","src","type","image"};p=[]
  for k,v in props.items():
   if k in ig:continue
   if isinstance(v,bool):v="on" if v else "off"
   p.append(f'{k}="{str(v).replace(chr(34),chr(39))}"')
  return " ".join(p)
 def a_shortcodes(self,secs):
  r=""
  for s in secs:
   r+=f'[et_pb_section fb_built="1" _builder_version="{DIVI_VERSION}" {self.props_a_sc(s.get("props",{}))}]'
   for f in s.get("content",[]):
    r+=f'[et_pb_row _builder_version="{DIVI_VERSION}" {self.props_a_sc(f.get("props",{}))}]'
    for c in f.get("content",[]):
     tc=c.get("props",{}).get("type","4_4");r+=f'[et_pb_column type="{tc}" _builder_version="{DIVI_VERSION}"]'
     for m in c.get("content",[]):
      t=m.get("type","et_pb_text");mp=m.get("props",{}).copy();h=mp.get("content","");am=self.props_a_sc(mp)
      if t=="et_pb_text":r+=f'[et_pb_text _builder_version="{DIVI_VERSION}" {am}]{h}[/et_pb_text]'
      elif t=="et_pb_button":r+=f'[et_pb_button button_text="{mp.get("button_text","")}" _builder_version="{DIVI_VERSION}" {am}][/et_pb_button]'
      elif t=="et_pb_image":r+=f'[et_pb_image src="{mp.get("src","")}" _builder_version="{DIVI_VERSION}" {am}][/et_pb_image]'
      elif t=="et_pb_divider":r+=f'[et_pb_divider _builder_version="{DIVI_VERSION}" {am}][/et_pb_divider]'
      elif t=="et_pb_blurb":ia=f'image="{mp.get("image","")}"' if mp.get("image") else "";r+=f'[et_pb_blurb title="{mp.get("title","")}" {ia} _builder_version="{DIVI_VERSION}" {am}]{h}[/et_pb_blurb]'
     r+='[/et_pb_column]'
    r+='[/et_pb_row]'
   r+='[/et_pb_section]'
  return r
 def setup_ui(self):
  s=ttk.Style();s.theme_use("clam")
  s.configure("TFrame",background="#1e1e1e");s.configure("TLabel",background="#1e1e1e",foreground="#ffffff",font=("Segoe UI",10))
  s.configure("TNotebook",background="#1e1e1e",borderwidth=0);s.configure("TCheckbutton",background="#1e1e1e",foreground="#ffffff")
  s.configure("TNotebook.Tab",background="#2d2d2d",foreground="#aaaaaa",padding=[12,6],font=("Segoe UI",10))
  s.map("TNotebook.Tab",background=[("selected","#d6af41")],foreground=[("selected","#000000")])
  self.notebook=ttk.Notebook(self.root);self.notebook.pack(fill=tk.BOTH,expand=True,padx=10,pady=(10,5))
  self.tab_config=ttk.Frame(self.notebook);self.tab_imagenes=ttk.Frame(self.notebook)
  self.tab_contenido=ttk.Frame(self.notebook);self.tab_ayuda=ttk.Frame(self.notebook)
  self.notebook.add(self.tab_config,text="  Configuracion  ");self.notebook.add(self.tab_imagenes,text="  Imagenes  ")
  self.notebook.add(self.tab_contenido,text="  Contenido  ");self.notebook.add(self.tab_ayuda,text="  Ayuda  ")
  self.setup_tab_config();self.setup_tab_imagenes();self.setup_tab_contenido();self.setup_tab_ayuda()
  bf=tk.Frame(self.root,bg="#1e1e1e");bf.pack(fill=tk.X,padx=10,pady=(0,10))
  tk.Button(bf,text="GENERAR JSON PARA DIVI",command=self.generar_json,bg="#d6af41",fg="#000000",font=("Segoe UI",12,"bold"),relief="flat",cursor="hand2",pady=12).pack(fill=tk.X)
 def setup_tab_config(self):
  f=ttk.Frame(self.tab_config,padding=20);f.pack(fill=tk.BOTH,expand=True)
  ttk.Label(f,text="Tema Visual:",font=("Segoe UI",11,"bold")).pack(anchor="w",pady=(0,5))
  self.combo_tema=ttk.Combobox(f,values=list(TEMAS.keys()),state="readonly",font=("Segoe UI",11),width=40)
  self.combo_tema.current(0);self.combo_tema.pack(fill=tk.X,pady=(0,10));self.combo_tema.bind("<<ComboboxSelected>>",self.cambiar_tema)
  self.preview_frame=tk.Frame(f,height=80);self.preview_frame.pack(fill=tk.X,pady=(0,15));self.preview_frame.pack_propagate(False)
  self.preview_label=tk.Label(self.preview_frame,font=("Segoe UI",13,"bold"));self.preview_label.pack(expand=True,fill=tk.BOTH,padx=20,pady=15)
  ttk.Separator(f).pack(fill=tk.X,pady=10);ttk.Label(f,text="Colores:",font=("Segoe UI",11,"bold")).pack(anchor="w",pady=(0,8))
  cf=tk.Frame(f,bg="#1e1e1e");cf.pack(fill=tk.X,pady=(0,10))
  tk.Label(cf,text="Fondo:",bg="#1e1e1e",fg="#ffffff").grid(row=0,column=0,sticky="w",padx=5,pady=4)
  self.btn_cf=tk.Button(cf,width=4,relief="flat",cursor="hand2",command=lambda:self.elegir_color("fondo"));self.btn_cf.grid(row=0,column=1,padx=8)
  self.lbl_cf=tk.Label(cf,text="#050505",bg="#1e1e1e",fg="#aaaaaa",font=("Consolas",10));self.lbl_cf.grid(row=0,column=2,sticky="w")
  tk.Label(cf,text="Acento:",bg="#1e1e1e",fg="#ffffff").grid(row=1,column=0,sticky="w",padx=5,pady=4)
  self.btn_ca=tk.Button(cf,width=4,relief="flat",cursor="hand2",command=lambda:self.elegir_color("acento"));self.btn_ca.grid(row=1,column=1,padx=8)
  self.lbl_ca=tk.Label(cf,text="#d6af41",bg="#1e1e1e",fg="#aaaaaa",font=("Consolas",10));self.lbl_ca.grid(row=1,column=2,sticky="w")
  ttk.Separator(f).pack(fill=tk.X,pady=10);ttk.Label(f,text="Efectos:",font=("Segoe UI",11,"bold")).pack(anchor="w",pady=(0,8))
  self.var_parallax=tk.BooleanVar(value=True);self.var_animaciones=tk.BooleanVar(value=True)
  self.var_glassmorphism=tk.BooleanVar(value=True);self.var_separadores=tk.BooleanVar(value=True);self.var_sombras=tk.BooleanVar(value=True)
  for var,txt in [(self.var_parallax,"Parallax"),(self.var_animaciones,"Animaciones"),(self.var_glassmorphism,"Efecto cristal"),(self.var_separadores,"Separadores"),(self.var_sombras,"Sombras")]:
   tk.Checkbutton(f,text=txt,variable=var,bg="#1e1e1e",fg="#ffffff",selectcolor="#2d2d2d",activebackground="#1e1e1e",activeforeground="#d6af41",font=("Segoe UI",10)).pack(anchor="w",pady=2)
 def setup_tab_imagenes(self):
  f=ttk.Frame(self.tab_imagenes,padding=20);f.pack(fill=tk.BOTH,expand=True)
  ttk.Label(f,text="URLs de Imagenes",font=("Segoe UI",12,"bold")).pack(anchor="w",pady=(0,5))
  ttk.Label(f,text="Usa [Imagen 1],[Imagen 2]... en el texto",foreground="#aaaaaa").pack(anchor="w",pady=(0,15))
  ttk.Label(f,text="Fondo Hero:",font=("Segoe UI",10,"bold")).pack(anchor="w")
  self.url_hero=tk.Entry(f,font=("Consolas",10),bg="#2d2d2d",fg="#ffffff",insertbackground="white",relief="flat")
  self.url_hero.pack(fill=tk.X,pady=(0,12),ipady=6)
  for i in range(1,7):
   ttk.Label(f,text=f"Imagen {i}:").pack(anchor="w",pady=(0,2))
   e=tk.Entry(f,font=("Consolas",10),bg="#2
d2d2d",fg="#ffffff",insertbackground="white",relief="flat");e.pack(fill=tk.X,pady=(0,8),ipady=5);self.entries_imagenes[str(i)]=e
 def setup_tab_contenido(self):
  f=ttk.Frame(self.tab_contenido,padding=20);f.pack(fill=tk.BOTH,expand=True)
  ttk.Label(f,text="Texto Estructurado",font=("Segoe UI",12,"bold")).pack(anchor="w",pady=(0,5))
  ttk.Label(f,text="[H1] [H2] [H3] [Parrafo] [Boton CTA 1] [Boton CTA 2] [Imagen 1] [Columna 1] [Tarjeta 1]",foreground="#aaaaaa",wraplength=700).pack(anchor="w",pady=(0,10))
  tf=tk.Frame(f,bg="#1e1e1e");tf.pack(fill=tk.BOTH,expand=True)
  sb=ttk.Scrollbar(tf);sb.pack(side=tk.RIGHT,fill=tk.Y)
  self.text_area=tk.Text(tf,wrap=tk.WORD,font=("Consolas",11),bg="#2d2d2d",fg="#ffffff",insertbackground="white",relief="flat",padx=10,pady=10,yscrollcommand=sb.set)
  self.text_area.pack(fill=tk.BOTH,expand=True);sb.config(command=self.text_area.yview)
  self.text_area.insert("1.0","1. Seccion Hero\n[H1] Titulo principal\n[H2] Subtitulo\n[Imagen 1]\n[Boton CTA 1]: Boton principal\n[Boton CTA 2]: Boton secundario\n\n2. Seccion Servicios\n[H2] Titulo servicios\n[Parrafo] Texto introductorio\n\n[Columna 1]\n[H3] Servicio 1\n[Parrafo] Descripcion 1\n\n[Columna 2]\n[H3] Servicio 2\n[Parrafo] Descripcion 2\n\n[Columna 3]\n[H3] Servicio 3\n[Parrafo] Descripcion 3\n\n3. Seccion Catalogo\n[H2] Titulo catalogo\n\n[Tarjeta 1]\n[H3] Producto 1\n[Parrafo] Descripcion producto 1\n[Imagen 2]\n\n[Tarjeta 2]\n[H3] Producto 2\n[Parrafo] Descripcion producto 2\n[Imagen 3]\n\n[Tarjeta 3]\n[H3] Producto 3\n[Parrafo] Descripcion producto 3\n[Imagen 4]\n\n4. Seccion CTA Final\n[H2] Titulo de cierre\n[Parrafo] Texto persuasivo\n[Boton CTA 1]: Contactar\n[Boton CTA 2]: Llamar")
 def setup_tab_ayuda(self):
  f=ttk.Frame(self.tab_ayuda,padding=20);f.pack(fill=tk.BOTH,expand=True)
  ttk.Label(f,text="Guia de Uso",font=("Segoe UI",13,"bold")).pack(anchor="w",pady=(0,15))
  ta=tk.Text(f,font=("Consolas",10),bg="#2d2d2d",fg="#cccccc",relief="flat",padx=15,pady=15,wrap=tk.WORD)
  ta.pack(fill=tk.BOTH,expand=True)
  ta.insert("1.0","[H1] Titulo principal\n[H2] Titulo seccion\n[H3] Titulo tarjeta\n[Parrafo] Texto\n[Boton CTA 1] Solido\n[Boton CTA 2] Transparente\n[Imagen 1] hasta [Imagen 6]\n[Columna 1][Columna 2][Columna 3]\n[Tarjeta 1][Tarjeta 2]...\n\nESTRUCTURA:\n1. Seccion Nombre\n\nFLUJO:\n1.Tema 2.URLs 3.Texto 4.Generar\n5.Vaciar Divi 6.Importar JSON")
  ta.config(state="disabled")
 def cambiar_tema(self,event=None):
  self.tema_actual=TEMAS[self.combo_tema.get()];self.actualizar_preview()
 def actualizar_preview(self):
  t=self.tema_actual
  self.preview_frame.config(bg=t["color_fondo"])
  self.preview_label.config(bg=t["color_fondo"],fg=t["color_acento"],text=f'{self.combo_tema.get()} | {t["color_fondo"]} | {t["color_acento"]}')
  self.btn_cf.config(bg=t["color_fondo"]);self.btn_ca.config(bg=t["color_acento"])
  self.lbl_cf.config(text=t["color_fondo"]);self.lbl_ca.config(text=t["color_acento"])
 def elegir_color(self,tipo):
  c=colorchooser.askcolor()[1]
  if c:
   if tipo=="fondo":
    self.tema_actual["color_fondo"]=c;self.btn_cf.config(bg=c);self.lbl_cf.config(text=c)
    self.preview_frame.config(bg=c);self.preview_label.config(bg=c)
   else:
    self.tema_actual["color_acento"]=c;self.btn_ca.config(bg=c);self.lbl_ca.config(text=c);self.preview_label.config(fg=c)
 def limpiar(self,t):
  return t.replace("\\n"," ").replace("\n"," ").replace('"',"'").strip()
 def animar(self,m,r="0ms"):
  if self.var_animaciones.get():
   t=self.tema_actual;m["props"]["animation_style"]=t["animacion"];m["props"]["animation_duration"]="800ms"
   m["props"]["animation_delay"]=r;m["props"]["animation_starting_opacity"]="0%"
  return m
 def mod_texto(self,texto,tipo="p",alinear="left",retraso="0ms"):
  t=self.tema_actual;texto=self.limpiar(texto)
  h=f"<{tipo}>{texto}</{tipo}>"
  sz=t["h1_size"] if tipo=="h1" else t["h2_size"] if tipo=="h2" else t["h3_size"] if tipo=="h3" else t["p_size"]
  m={"type":"et_pb_text","props":{"_builder_version":DIVI_VERSION,"content":h,"text_orientation":alinear,"background_layout":t["background_layout"],"header_font":t["fuente_titulo"],"header_text_color":t["color_texto"],"header_2_font":t["fuente_titulo"],"header_2_text_color":t["color_texto"],"header_3_font":t["fuente_titulo"],"header_3_text_color":t["color_acento"],"text_font":t["fuente_parrafo"],"text_text_color":t["color_texto_secundario"],"header_font_size":sz,"text_font_size":t["p_size"],"text_line_height":"1.8em","header_line_height":"1.2em","custom_margin":"0px|0px|20px|0px|false|false"}}
  return self.animar(m,retraso)
 def mod_boton(self,texto,solido=True,retraso="0ms"):
  t=self.tema_actual;texto=self.limpiar(texto).replace("📲","").replace("💬","").replace("📞","").strip()
  m={"type":"et_pb_button","props":{"_builder_version":DIVI_VERSION,"button_text":texto,"custom_button":"on","button_text_color":"#000000" if solido else t["color_acento"],"button_bg_color":t["color_acento"] if solido else "transparent","button_border_color":t["color_acento"],"button_border_width":"2px","button_border_radius":"50px","button_font":t["fuente_titulo"],"button_use_icon":"off","custom_padding":"15px|35px|15px|35px|false|false","button_alignment":"center","box_shadow_style":"preset1" if (solido and self.var_sombras.get()) else "none"}}
  return self.animar(m,retraso)
 def mod_imagen(self,num):
  t=self.tema_actual
  if num=="hero":url=self.url_hero.get().strip()
  else:
   e=self.entries_imagenes.get(str(num));url=e.get().strip() if e else ""
  if not url:url=f"https://via.placeholder.com/800x500/111111/d6af41?text=Imagen+{num}"
  return {"type":"et_pb_image","props":{"_builder_version":DIVI_VERSION,"src":url,"align":"center","force_fullwidth":"on","border_radii":t["border_radius"],"border_width_all":"1px","border_color_all":t["color_acento"],"box_shadow_style":"preset1" if self.var_sombras.get() else "none","custom_margin":"0px|0px|20px|0px|false|false","animation_style":"fade" if self.var_animaciones.get() else "none","animation_duration":"1000ms"}}
 def mod_separador(self):
  t=self.tema_actual
  return {"type":"et_pb_divider","props":{"_builder_version":DIVI_VERSION,"color":t["color_acento"],"divider_style":"solid","divider_weight":"3px","max_width":"80px","module_alignment":"center","custom_margin":"10px|0px|30px|0px|false|false"}}
 def mod_tarjeta(self,titulo,desc,url_img=""):
  t=self.tema_actual;titulo=self.limpiar(titulo);desc=self.limpiar(desc)
  css="backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);" if (t.get("glassmorphism") and self.var_glassmorphism.get()) else ""
  p={"_builder_version":DIVI_VERSION,"title":titulo,"content":f"<p>{desc}</p>","use_icon":"off","background_color":t["color_tarjeta"],"background_layout":t["background_layout"],"header_font":t["fuente_titulo"],"header_text_color":t["color_texto"],"header_font_size":t["h3_size"],"body_font":t["fuente_parrafo"],"body_text_color":t["color_texto_secundario"],"body_line_height":"1.7em","custom_padding":"30px|30px|30px|30px|true|true","border_radii":t["border_radius"],"border_width_all":"1px","border_color_all":t["color_acento"],"box_shadow_style":"preset1" if self.var_sombras.get() else "none","text_orientation":"left"}
  if css:p["custom_css_main_element"]=css
  if url_img:p["image"]=url_img
  return self.animar({"type":"et_pb_blurb","props":p},"100ms")
 def crear_seccion(self,filas,es_hero=False,url_fondo=""):
  t=self.tema_actual
  p={"_builder_version":DIVI_VERSION,"background_color":t["color_fondo"],"custom_padding":"120px|0px|120px|0px|false|false" if es_hero else t["padding_seccion"]}
  if es_hero:
   p["min_height"]="100vh";p["height"]="auto"
   if url_fondo:
    p["background_image"]=url_fondo;p["background_size"]="cover";p["background_position"]="center_center"
    p["background_color_gradient_overlays_image"]="on";p["background_color_gradient_type"]="linear"
    p["background_color_gradient_direction"]="180deg";p["background_color_gradient_start"]="rgba(0,0,0,0.85)"
    p["background_color_gradient_end"]="rgba(0,0,0,0.4)"
    if self.var_parallax.get() and t["parallax"]=="on":p["parallax"]="on";p["parallax_method"]="css"
  return {"type":"et_pb_section","props":p,"content":filas}
 def crear_fila(self,cols):
  return {"type":"et_pb_row","props":{"_builder_version":DIVI_VERSION,"width":"89%","max_width":"1100px","custom_padding":"30px|0px|30px|0px|false|false"},"content":cols}
 def crear_col(self,tipo,mods):
  return {"type":"et_pb_column","props":{"_builder_version":DIVI_VERSION,"type":tipo},"content":mods}
 def generar_json(self):
  txt=self.text_area.get("1.0",tk.END).strip()
  if not txt:messagebox.showwarning("Error","Texto vacio.");return
  secs=[];bloques=re.split(r'\d+\.\s+[Ss]ecci[oó]n',txt);es_primera=True
  for bloque in bloques:
   if not bloque.strip():continue
   cols=[{"tipo":"4_4","mods":[]}];ci=0;en_cols=False;en_tarj=False;tt="";td="";ti="";ret=0
   for linea in bloque.split("\n"):
    linea=linea.strip()
    if not linea or linea.startswith("("):continue
    if re.search(r'\[Columna\s*1\]',linea,re.I):
     en_cols=True;cols=[{"tipo":"1_3","mods":[]},{"tipo":"1_3","mods":[]},{"tipo":"1_3","mods":[]}];ci=0;continue
    elif re.search(r'\[Columna\s*2\]',linea,re.I):ci=1;continue
    elif re.search(r'\[Columna\s*3\]',linea,re.I):ci=2;continue
    elif re.search(r'\[Tarjeta\s*\d+\]',linea,re.I):
     if tt:cols[ci]["mods"].append(self.mod_tarjeta(tt,td,ti))
     if not en_tarj:
      en_tarj=True;cols=[{"tipo":"1_3","mods":[]
},{"tipo":"1_3","mods":[]},{"tipo":"1_3","mods":[]}];ci=0
     else:ci=(ci+1)%3
     tt="";td="";ti="";continue
    cm=cols[ci]["mods"];d=f"{ret}ms"
    if re.search(r'\[H1\]',linea,re.I):
     tx=re.sub(r'\[H1\]','',linea,flags=re.I).split(":")[-1].strip()
     cm.append(self.mod_texto(tx,"h1","center","0ms"))
     if self.var_separadores.get():cm.append(self.mod_separador())
     ret+=150
    elif re.search(r'\[H2\]|\[Subt',linea,re.I):
     tx=re.sub(r'\[H2\]|\[Subt[ií]tulo[^\]]*\]','',linea,flags=re.I).split(":")[-1].strip()
     cm.append(self.mod_texto(tx,"h2","left" if en_cols else "center",d))
     if self.var_separadores.get() and not en_cols:cm.append(self.mod_separador())
     ret+=150
    elif re.search(r'\[H3\]|^[Tt][ií]tulo:',linea,re.I):
     tx=re.sub(r'\[H3\]','',linea,flags=re.I).replace("Titulo:","").replace("Título:","").strip()
     if en_tarj:tt=tx
     else:cm.append(self.mod_texto(tx,"h3","left",d))
     ret+=100
    elif re.search(r'\[P[aá]rrafo\]|\[Texto|^[Tt]exto breve:',linea,re.I):
     tx=re.sub(r'\[P[aá]rrafo\]|\[Texto[^\]]*\]','',linea,flags=re.I).replace("Texto breve:","").replace("texto breve:","").strip()
     if en_tarj:td=tx
     elif tx:cm.append(self.mod_texto(tx,"p","left" if en_cols else "center",d))
     ret+=100
    elif re.search(r'\[Bot[oó]n CTA 1',linea,re.I):
     tx=linea.split("]")[-1].split(":")[-1].strip()
     if tx:cm.append(self.mod_boton(tx,solido=True,retraso=d))
     ret+=150
    elif re.search(r'\[Bot[oó]n CTA 2',linea,re.I):
     tx=linea.split("]")[-1].split(":")[-1].strip()
     if tx:cm.append(self.mod_boton(tx,solido=False,retraso=d))
     ret+=150
    elif re.search(r'\[Imagen',linea,re.I):
     mu=re.search(r'https?://[^\]]+',linea)
     if mu:url_i=mu.group(0)
     else:
      nm=re.search(r'\d+',linea);num=nm.group(0) if nm else "1"
      e=self.entries_imagenes.get(num);url_i=e.get().strip() if e else ""
      if not url_i:url_i=f"https://via.placeholder.com/800x500/111111/d6af41?text=Imagen+{num}"
     if en_tarj:ti=url_i
     else:
      im=self.mod_imagen("1");im["props"]["src"]=url_i;cm.append(im)
   if tt:cols[ci]["mods"].append(self.mod_tarjeta(tt,td,ti))
   cv=[c for c in cols if len(c["mods"])>0]
   if not cv:continue
   cd=[self.crear_col(c["tipo"],c["mods"]) for c in cv]
   uf=self.url_hero.get().strip() if es_primera else ""
   secs.append(self.crear_seccion([self.crear_fila(cd)],es_hero=es_primera,url_fondo=uf))
   es_primera=False
  if not secs:messagebox.showerror("Error","Sin contenido valido.");return
  sc=self.a_shortcodes(secs)
  lf={"context":"et_builder","data":{"0":sc},"presets":{},"global_colors":[["gcid-primary-color",{"color":self.tema_actual["color_acento"],"active":"yes"}],["gcid-secondary-color",{"color":self.tema_actual["color_acento"],"active":"yes"}],["gcid-heading-color",{"color":self.tema_actual["color_texto"],"active":"yes"}],["gcid-body-color",{"color":self.tema_actual["color_texto_secundario"],"active":"yes"}]],"images":[],"thumbnails":[]}
  ruta=filedialog.asksaveasfilename(defaultextension=".json",filetypes=[("JSON","*.json")],initialfile="landing_divi_pro.json",title="Guardar JSON")
  if ruta:
   with open(ruta,"w",encoding="utf-8") as f:json.dump(lf,f,ensure_ascii=False,separators=(",",":"))
   messagebox.showinfo("Listo","JSON guardado.\n\n1. Vacia Divi\n2. Importa desde Portabilidad\n3. Guarda")
if __name__=="__main__":
 root=tk.Tk();app=DiviGeneratorPro(root);root.mainloop()
