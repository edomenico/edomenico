import numpy as np  # np mean, np random
import pandas as pd  # read csv, df manipulation
import uuid
import sys
import io
import os
from datetime import datetime, timedelta, date
from datetime import datetime, timezone
import time
from streamlit import runtime

from streamlit.web import cli as stcli
import streamlit as st
import pyttsx3
from gtts import gTTS
global estacao, df,iii
# from csv2pdf import convert
# from io import BytesIO

from fpdf import FPDF
import hashlib


def main():
    
    def obter_tempopresente(linha):
        tempo_presente=""

        if (linha.find(' RA ')) > 0:
            tempo_presente="Chuva moderada"
        elif (linha.find(' -RA ')) > 0:
            tempo_presente = "Chuva leve"
        elif (linha.find(' +RA ')) > 0:
            tempo_presente = "Chuva forte"
        elif (linha.find(' FG ')) > 0:
            tempo_presente = "Nevoeiro"
        elif (linha.find(' -DZ ')) > 0:
            tempo_presente = "Chuvisco leve"
        elif (linha.find( '+DZ ')) > 0:
            tempo_presente = "Chuvisco forte"
        elif (linha.find(' DZ ')) > 0:
            tempo_presente = "Chuvisco moderado"
        elif (linha.find(' TS ')) > 0:
            tempo_presente = "Trovoada"
        elif (linha.find(' -TSRA ')) > 0:
            tempo_presente = "Trovoada com chuva leve"
        elif (linha.find(' +TSRA ')) > 0:
            tempo_presente = "Trovoada com chuva forte"
        elif (linha.find(' TSRA ')) > 0:
            tempo_presente = "Trovoada com chuva moderada"
        elif (linha.find(' BR ')) > 0:
            tempo_presente = "Névoa Úmida"
        elif (linha.find(' HZ ')) > 0:
            tempo_presente = "Névoa seca"
        elif (linha.find(' FU' ))> 0:
            tempo_presente = "Fumaça"
        elif (linha.find(' VCTS ')) > 0:
            tempo_presente = "Trovoada na vizinhança"
        elif (linha.find(' SHRA ')) > 0:
            tempo_presente = "Pancadas de chuva moderada"
        elif (linha.find(' -SHRA ')) > 0:
            tempo_presente = "Pancadas de chuva leve"
        elif (linha.find(' +SHRA ' )) > 0:
            tempo_presente = "Pancadas de chuva forte"
        elif (linha.find(' VCSH' )) > 0:
            tempo_presente = "Pancadas de chuva na vizinhança"
        elif (linha.find( ' BCFG' )) > 0:
            tempo_presente = "Banco de nevoeiro"
        elif (linha.find( ' RETS ' )) > 0:
            tempo_presente = "Trovoada no tempo passado"
        return tempo_presente


    def obter_estacao(nome):
        if nome=='JR':
            nome_extenso = "Jacarepaguá"
        elif nome=='MI':
            nome_extenso="Marica"
        elif nome=='ES':
            nome_extenso = "São Pedro da Aldeia"
        elif nome=='ME':
            nome_extenso="Macaé"
        elif nome=='FS':
            nome_extenso = "Farol de São Tomé"
        elif nome=='CP':
            nome_extenso="Campos"
        elif nome=='RJ':
            nome_extenso = "Santos Dumont"
        elif nome=='CB':
            nome_extenso="Cabo Frio"
        elif nome=='VT':
            nome_extenso = "Vitória"
        elif nome=='PS':
            nome_extenso="Porto Seguro"
        elif nome=='GL':
            nome_extenso = "Galeão"
        elif nome=='NT':
            nome_extenso="Natal"
        elif nome=='MS':
            nome_extenso = "Mossoró"
        elif nome=='AC':
            nome_extenso="Aracati"
        elif nome=='JE':
            nome_extenso = "Jericoacara"
        elif nome=='PB':
            nome_extenso="Parnaíba"
        elif nome=='AR':
            nome_extenso = "Aracaju"
        elif nome=='MO':
            nome_extenso="Maceió"
        elif nome=='RF':
            nome_extenso = "Recife"
        elif nome=='JP':
            nome_extenso="João Pessoa"
        elif nome=='SG':
            nome_extenso = "São Gonçalo do Amarante"
        elif nome=='FZ':
            nome_extenso="Fortaleza"
        elif nome=='SL':
            nome_extenso = "São Luis"
        elif nome=='TE':
            nome_extenso="Teresina"
        elif nome=='JU':
            nome_extenso = "Juazeiro do Norte"
        elif nome=='KG':
            nome_extenso="Campina Grande"
        elif nome=='FN':
            nome_extenso = "Fernando de Noronha"
        elif nome=='PL':
            nome_extenso="Petrolina"
        elif nome=='PJ':
            nome_extenso = "Palmas"




        elif nome == 'RD':
            nome_extenso = "Rodonópoles"
        elif nome == 'VH':
            nome_extenso = "Vilhena"
        elif nome == 'JI':
            nome_extenso = "Ji Paraná"
        elif nome == 'RB':
            nome_extenso = "Rio Branco"
        elif nome == 'CY':
            nome_extenso = "Cuiabá"
        elif nome == 'PV':
            nome_extenso = "Porto Velho"
        elif nome == 'CZ':
            nome_extenso = "Cruzeiro do Sul"
        elif nome == 'TT':
            nome_extenso = "Tabatinga"
        elif nome == 'IZ':
            nome_extenso = "Imperatriz"
        elif nome == 'MA':
            nome_extenso = "Maraba"
        elif nome == 'CJ':
            nome_extenso = "Caraja"
        elif nome == 'HT':
            nome_extenso = "Altamira"
        elif nome == 'TB':
            nome_extenso = "Trombetas"
        elif nome == 'OI':
            nome_extenso = "Oiapoque"
        elif nome == 'BE':
            nome_extenso = "Belém"
        elif nome == 'MQ':
            nome_extenso = "Macapá"
        elif nome == 'SN':
            nome_extenso = "Santarém"
        elif nome == 'SO':
            nome_extenso = "Sorriso"
        elif nome == 'SI':
            nome_extenso = "Sinop"
        elif nome == 'AT':
            nome_extenso = "Alta Floresta"
        elif nome == 'IH':
            nome_extenso = "Itaituba"
        elif nome == 'MY':
            nome_extenso = "Manicoré"
        elif nome == 'TF':
            nome_extenso = "Tefé"
        elif nome == 'UY':
            nome_extenso = "Porto Urucu"
        elif nome == 'UA':
            nome_extenso = "São Gabriel da Cachoeira"
        elif nome == 'EG':
            nome_extenso = "Eduardo Gomes"
        elif nome == 'BV':
            nome_extenso = "Boa Vista"

        return nome_extenso
    def obter_visibilidade(linha):
        if (linha.find(' 5000 ')) > 0:
            visibilidade = "cinco mil"
        elif (linha.find(' 4900 ')) > 0:
            visibilidade = "quatro mil e novecentos"
        elif (linha.find(' 4800 ')) > 0:
            visibilidade = "quatro mil e oitocentos"
        elif (linha.find(' 4700 ')) > 0:
            visibilidade = "quatro mil e setecentos"
        elif (linha.find(' 4600 ')) > 0:
            visibilidade = "quatro mil e seiscentos"
        elif (linha.find(' 4500 ')) > 0:
            visibilidade = "quatro mil e quinhentos"
        elif (linha.find(' 4400 ')) > 0:
            visibilidade = "quatro mil e quatrocentos"
        elif (linha.find(' 4300 ')) > 0:
            visibilidade = "quatro mil e trezentos"
        elif (linha.find(' 4200 ')) > 0:
            visibilidade = "quatro mil e duzentos"
        elif (linha.find(' 4100 ')) > 0:
            visibilidade = "quatro mil e cem"
        elif (linha.find(' 4000 ')) > 0:
            visibilidade = "quatro mil "
        elif (linha.find(' 3900 ')) > 0:
            visibilidade = "três mil e novecentos"
        elif (linha.find(' 3800 ')) > 0:
            visibilidade = "três mil e oitocentos"
        elif (linha.find(' 3700 ')) > 0:
            visibilidade = "três mil e setecentos"
        elif (linha.find(' 3600 ')) > 0:
            visibilidade = "três mil e seiscentos"
        elif (linha.find(' 3500 ')) > 0:
            visibilidade = "três mil e quinhentos"
        elif (linha.find(' 3400 ')) > 0:
            visibilidade = "três mil e quatrocentos"
        elif (linha.find(' 3300 ')) > 0:
            visibilidade = "três mil e trezentos"
        elif (linha.find(' 3200 ')) > 0:
            visibilidade = "três mil e duzentos"
        elif (linha.find(' 3100 ')) > 0:
            visibilidade = "três mil e cem"
        elif (linha.find(' 3000 ')) > 0:
            visibilidade = "três mil"

        elif (linha.find(' 2900 ')) > 0:
            visibilidade = "dois mil e novecentos"
        elif (linha.find(' 2800 ')) > 0:
            visibilidade = "dois mil e oitocentos"
        elif (linha.find(' 2700 ')) > 0:
            visibilidade = "dois mil e setecentos"
        elif (linha.find(' 2600 ')) > 0:
            visibilidade = "dois mil e seiscentos"
        elif (linha.find(' 2500 ')) > 0:
            visibilidade = "dois mil e quinhentos"
        elif (linha.find(' 2400 ')) > 0:
            visibilidade = "dois mil e quatrocentos"
        elif (linha.find(' 2300 ')) > 0:
            visibilidade = "dois mil e trezentos"
        elif (linha.find(' 2200 ')) > 0:
            visibilidade = "dois mil e duzentos"
        elif (linha.find(' 2100 ')) > 0:
            visibilidade = "dois mil e cem"
        elif (linha.find(' 2000 ')) > 0:
            visibilidade = "dois mil"

        elif (linha.find(' 1900 ')) > 0:
            visibilidade = "mil e novecentos"
        elif (linha.find(' 1800 ')) > 0:
            visibilidade = "mil e oitocentos"
        elif (linha.find(' 1700 ')) > 0:
            visibilidade = "mil e setecentos"
        elif (linha.find(' 1600 ')) > 0:
            visibilidade = "mil e seiscentos"
        elif (linha.find(' 1500 ')) > 0:
            visibilidade = "mil e quinhentos"
        elif (linha.find(' 1400 ')) > 0:
            visibilidade = "mil e quatrocentos"
        elif (linha.find(' 1300 ')) > 0:
            visibilidade = " mil e trezentos"
        elif (linha.find(' 1200 ')) > 0:
            visibilidade = "mil e duzentos"
        elif (linha.find(' 1100 ')) > 0:
            visibilidade = "mil e cem"
        elif (linha.find(' 1000 ')) > 0:
            visibilidade = " mil"

        elif (linha.find(' 0900 ')) > 0:
            visibilidade = "novecentos"
        elif (linha.find(' 0800 ')) > 0:
            visibilidade = "oitocentos"
        elif (linha.find(' 0700 ')) > 0:
            visibilidade = "setecentos"
        elif (linha.find(' 0600 ')) > 0:
            visibilidade = "seiscentos"
        elif (linha.find(' 0500 ')) > 0:
            visibilidade = "quinhentos"
        elif (linha.find(' 0400 ')) > 0:
            visibilidade = "quatrocentos"
        elif (linha.find(' 0300 ')) > 0:
            visibilidade = "trezentos"
        elif (linha.find(' 0200 ')) > 0:
            visibilidade = "duzentos"
        elif (linha.find(' 0100 ')) > 0:
            visibilidade = " cem"
        elif (linha.find(' 0050 ')) > 0:
            visibilidade = "cinquenta"
        elif (linha.find(' VV001 ')) > 0:
            visibilidade = "Visibilidade vertical zero zero um"
        else:
            visibilidade=""
        return visibilidade
    def obter_teto(linha):
        if linha=="1500":
            teto="mil e quinhentos pés"

        elif linha=="1400":
            teto="mil e quatrocentos pés"
        elif linha == "1300":
            teto = "mil e trezentos pés"
        elif linha == "1200":
            teto = "mil e duzentos pés"
        elif linha=="1100":
            teto="mil e cem pés"
        elif linha == "1000":
            teto = "mil  pés"
        elif linha == "900":
            teto = "novecentos pés"
        elif linha == "800":
            teto = "oitocentos pés"
        elif linha == "700":
            teto = "setecentos pés"
        elif linha == "600":
            teto = "seiscentos pés"
        elif linha == "500":
            teto = "quinhentos pés"
        elif linha == "400":
            teto = "quatrocentos pés"
        elif linha == "300":
            teto = "trezentos pés"
        elif linha == "200":
            teto = "duzentos pés"
        elif linha == "100":
            teto = "cem pés"
        return teto
    def audio(texto):
        placeholder_audio = st.empty()
        
        
        tts = gTTS(text=texto, lang="pt", tld="com.br")
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
            
        placeholder_audio.audio(audio_bytes, format="audio/mp3", autoplay=True)
        tempo_estimado = (len(texto) / 12) + 1.5
        time.sleep(tempo_estimado)

          # Limpa o placeholder (remove o player da interface)
        placeholder_audio.empty()
        
    #def destacar_linha(row, cor_escolhida):
        
        #cor_escolhida["cor"] = "verde"
    def destacar_linha(row, junta_audio):
        placeholder_audio = st.empty()

        tempopresente=""
        friend = pyttsx3.init()
        #if row['Localidade'].find('SB') > 0:
           
            
            #nome_estacao=obter_estacao((row['Localidade'][row['Localidade'].find('SB') + 2:row['Localidade'].find('SB') + 4]))
        if row['Localidade'].find('SSKW') > 0:
            nome_estacao="Cacoal"
        elif row['Localidade'].find('SWPI')> 0:
            nome_estacao="Parintins"
        elif row['Localidade'].find('SWEI')> 0:
            nome_estacao="Eurinepé"
        elif row['Localidade'].find('SWGN') > 0:
            nome_estacao="Araguaina"
        elif row['Localidade'].find('SNRU')> 0:
            nome_estacao="Caruaru"
        elif row['Localidade'].find('SB') > 0:
            nome_estacao=obter_estacao((row['Localidade'][row['Localidade'].find('SB') + 2:row['Localidade'].find('SB') + 4]))
                
            
        texto_estacao=("Atenção " + nome_estacao + " ")
        texto=""
            #placeholder_audio = st.empty()
            #texto = ("Olá, testando áudio no Streamlit.")
            #tts = gTTS(text=texto, lang="pt", tld="com.br")
            #audio_bytes = io.BytesIO()
            #tts.write_to_fp(audio_bytes)
            #audio_bytes.seek(0)
            #audio(texto)
        #junta_audio["audio"] = junta_audio["audio"] +texto
            
             
            
           # placeholder_audio.audio(audio_bytes, format="audio/mp3")#, autoplay=True)
            
            
            
           




        # Define a cor de fundo e do texto conforme a condição

        if row['Localidade'].find('BKN') > 0 or row['Localidade'].find('OVC') > 0:
            if (row['Localidade'].find('BKN') )> 0:


                if int(row['Localidade'][row['Localidade'].find('BKN')+3:(row['Localidade'].find('BKN')+6)]) <=15:
                    #friend = pyttsx3.init()
                    teto=obter_teto(str(int(row['Localidade'][row['Localidade'].find('BKN')+3:(row['Localidade'].find('BKN')+6)])*100))
                    friend.say(teto)
                    texto=texto_estacao+texto+" "+teto
                    #friend.say("Teto de"+ str(int(row['Localidade'][row['Localidade'].find('BKN')+3:(row['Localidade'].find('BKN')+6)])*100)+"pés")
                    visibilidade=obter_visibilidade(row['Localidade'])
                    if visibilidade !="":
                        friend.say(visibilidade+"metros")
                        texto=texto+" "+(visibilidade+"metros")
                    tempopresente = obter_tempopresente(row['Localidade'])
                    friend.say(tempopresente)
                    #texto=texto_estacao+texto+" "+(tempopresente)
                    texto=texto+" "+(tempopresente)
                    friend.runAndWait()
                    junta_audio["audio"] = junta_audio["audio"] + texto
                    #audio(texto)
                    return ['background-color: #ffcccc; color: #900000'] * len(row)
            else:
                if int(row['Localidade'][row['Localidade'].find('OVC') + 3:(row['Localidade'].find('OVC') + 6)]) <= 15:
                    teto = obter_teto(str(int(row['Localidade'][row['Localidade'].find('OVC') + 3:(row['Localidade'].find('OVC') + 6)]) * 100))
                    friend.say(teto)
                    texto=texto_estacao+texto+teto

                    #friend.say("Teto de" + str(int(row['Localidade'][row['Localidade'].find('OVC') + 3:(row['Localidade'].find('OVC') + 6)]) * 100) + "pés")
                    visibilidade = obter_visibilidade(row['Localidade'])
                    if visibilidade !="":
                        friend.say(visibilidade+"metros")
                        texto=texto+" "+(visibilidade+"metros")
                        

                    tempopresente = obter_tempopresente(row['Localidade'])
                    friend.say(tempopresente)
                     #texto=texto_estacao+texto+" "+(tempopresente)
                    texto=texto+" "+(tempopresente)
                    #audio(texto)
                    junta_audio["audio"] = junta_audio["audio"] + texto
                    friend.runAndWait()
                    return ['background-color: #ffcccc; color: #900000'] * len(row)


        # if (row['Localidade'].find(' 5000 ') > 0 or row['Localidade'].find(' 4900 ')>0 or row['Localidade'].find(' 4800 ') > 0\
        #         or row['Localidade'].find(' 4700 ')>0 or row['Localidade'].find(' 4600 ') > 0\
        #         or row['Localidade'].find(' 4500 ')>0 or row['Localidade'].find(' 4400 ') > 0\
        #         or row['Localidade'].find(' 4300 ')>0 or row['Localidade'].find(' 4200 ') > 0\
        #         or row['Localidade'].find(' 4100 ')>0 or row['Localidade'].find(' 4000 ') > 0\
        #         or row['Localidade'].find(' 3900 ')>0 or row['Localidade'].find(' 3800 ') > 0\
        #         or row['Localidade'].find(' 3500 ')>0 or row['Localidade'].find(' 3400 ') > 0\
        #         or row['Localidade'].find(' 3700 ')>0 or row['Localidade'].find(' 3600 ') > 0\
        #         or row['Localidade'].find(' 3300 ')>0 or row['Localidade'].find(' 3200 ') > 0\
        #         or row['Localidade'].find(' 3100 ')>0 or row['Localidade'].find(' 3000 ') > 0\
        #         or row['Localidade'].find(' 2900 ')>0 or row['Localidade'].find(' 2800 ') > 0\
        #         or row['Localidade'].find(' 2700 ')>0 or row['Localidade'].find(' 2600 ') > 0\
        #         or row['Localidade'].find(' 2500 ')>0 or row['Localidade'].find(' 2400 ') > 0\
        #         or row['Localidade'].find(' 2300 ')>0 or row['Localidade'].find(' 2200 ') > 0\
        #         or row['Localidade'].find(' 2100 ')>0 or row['Localidade'].find(' 2000 ') > 0\
        #         or row['Localidade'].find(' 1900 ')>0 or row['Localidade'].find(' 1800 ') > 0\
        #         or row['Localidade'].find(' 1700 ')>0 or row['Localidade'].find(' 1600 ') > 0\
        #         or row['Localidade'].find(' 1500 ')>0 or row['Localidade'].find(' 1400 ') > 0\
        #         or row['Localidade'].find(' 1300 ')>0 or row['Localidade'].find(' 1200 ') > 0\
        #         or row['Localidade'].find(' 1100 ')>0 or row['Localidade'].find(' 1000 ') > 0\
        #         or row['Localidade'].find(' 0900 ')>0 or row['Localidade'].find(' 0800 ') > 0\
        #         or row['Localidade'].find(' 0700 ')>0 or row['Localidade'].find(' 0600 ') > 0\
        #         or row['Localidade'].find(' 0500 ')>0 or row['Localidade'].find(' 0400 ') > 0\
        #         or row['Localidade'].find(' 0300 ')>0 or row['Localidade'].find(' 0200 ') > 0\
        #         or row['Localidade'].find(' 0100 ')>0 or row['Localidade'].find(' 0050 ') > 0):
        #     #and row['Localidade'].find('KT')<=0:
        #     friend.say("Visibilidade" +row['Localidade'][row['Localidade'].find('KT')+2:row['Localidade'].find('KT')+7]+" metros")
        visibilidade = obter_visibilidade(row['Localidade'])
        if visibilidade != "":
            friend.say(visibilidade + "metros")
            texto=texto+(visibilidade + "metros")
            tempopresente = obter_tempopresente(row['Localidade'])
            friend.say(tempopresente)
            texto=texto_estacao+texto+tempopresente
            junta_audio["audio"] = junta_audio["audio"] + texto
            #audio(texto)
            friend.runAndWait()
            return ['background-color: #d1e7dd; color: #0f5132'] * len(row)
            #friend.runAndWait()

            #return ['background-color: #fff3cd; color: #856404'] * len(row)
            #else:

        # if (row['Localidade'].find('RA') > 0 or row['Localidade'].find('TCU') > 0 or row['Localidade'].find('-RA') > 0\
        #                 or row['Localidade'].find('VCTS')>0 or row['Localidade'].find('TS') > 0 \
        #                 or row['Localidade'].find('+RA') > 0 or row['Localidade'].find('+SHRA') > 0 \
        #                 or row['Localidade'].find('-SHRA') > 0 or row['Localidade'].find('SHRA') > 0 \
        #                 or row['Localidade'].find('+DZ') > 0 or row['Localidade'].find('-DZ') > 0 \
        #                 or row['Localidade'].find('DZ')>0 or row['Localidade'].find('BCFG') > 0 or row['Localidade'].find('FU') > 0):
        #     return ['background-color: #d1e7dd; color: #0f5132'] * len(row)
        tempopresente = obter_tempopresente(row['Localidade'])
        if tempopresente!="":
            friend.say(tempopresente)
            texto=texto_estacao+texto+tempopresente
            junta_audio["audio"] = junta_audio["audio"] + texto
            #audio(texto)
            friend.runAndWait()

            return ['background-color: #d1e7dd; color: #0f5132'] * len(row)


        else:
            #junta_audio["audio"] = ""
            return ['background-color: transparent; color: #000000'] * len(row)

        #return ['background-color: transparent; color: #000000'] * len(row)
        
        return [''] * len(row)
    
    def gerar_pdf(dataframe):
        pdf = FPDF(orientation="L", unit="mm", format="A4")  # "L" = Paisagem (ajuda com muitas colunas)
        pdf.add_page()
        pdf.set_font("Helvetica", size=9)
       # for i in range(1, 2):
       #     pdf.cell(0, 10, 'URL: https://api redemet.decea.mil.br/mensagens/taf/SBRD,SBVH,SBJI,SBRB,SBCY,SBPV,SBCZ,SBTT,SBIZ,SBMA,SBCJ,SBHT,SBTB,SBOI,SBBE,SBMQ,SBSN,SBSO,SBSI,SBAT,SBIH,', new_x="LMARGIN", new_y="NEXT")
       # pdf.cell(0, 8, "SBMY,SBTF,SBUA,SBEG,SBBV?api_key={CHAVE API}&data_ini=2026120118&data_fim=2026120118", new_x="LMARGIN", new_y="NEXT")
       # # Cria tabela nativa que ajusta larguras e quebra linhas automaticamente
        with pdf.table(col_widths=(1000, 300, 0)) as table:
            # Cabeçalho
            row = table.row()
            for col in dataframe.columns:
                row.cell(str(col))
            # Dados
            for _, data_row in dataframe.iterrows():
                row = table.row()
                for item in data_row:
                    row.cell(str(item))

        return bytes(pdf.output())

    def df_to_pdf_bytes(df: pd.DataFrame) -> bytes:
        pdf = FPDF(orientation="L", unit="mm", format="A4")
        pdf.add_page()
        pdf.set_font("Helvetica", size=9)

        # Calcula largura simples por coluna
        col_width = (pdf.w - 20) / max(len(df.columns), 1)
        row_height = 20

        # Cabeçalho
        pdf.set_font("Helvetica", style="B", size=9)
        for col in df.columns:
            pdf.cell(col_width, row_height, str(col)[:70], border=1)
        pdf.ln(row_height)

        # Linhas
        pdf.set_font("Helvetica", size=8)
        for _, row in df.iterrows():
            for val in row:
                pdf.cell(col_width, row_height, str(val)[:300], border=1)
            pdf.ln(row_height)

        out = pdf.output()
        return bytes(out) if isinstance(out, (bytes, bytearray)) else out.encode("latin-1")

    def gerar_pdf_tabela(dataframe: pd.DataFrame) -> bytes:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, "Relatório de Tabela", ln=True)
        pdf.set_font("Helvetica", "B", 10)

        col_w = pdf.epw / len(dataframe.columns)
        row_h = 8

        for col in dataframe.columns:
            pdf.cell(col_w, row_h, str(col), border=1)
        pdf.ln(row_h)

        pdf.set_font("Helvetica", "", 10)
        for _, row in dataframe.iterrows():
            for val in row:
                pdf.cell(col_w, row_h, str(val), border=1)
            pdf.ln(row_h)

        buf = BytesIO()
        pdf.output(buf)
        return buf.getvalue()

    def consulta(tipo, datai, horai, dataf, horaf, area):

        import datetime
        import time
        import requests
        import pandas as pd
        import json
        from datetime import datetime, timedelta, date
        from bs4 import BeautifulSoup
        estacaoasw = []

        cab = 'Localidade,Data/hora,Data,Mensagem'
        arquivo = []

        f = open("metarteste.csv", "w")
        f.write(cab)
        arquivo.append(cab)

        data_hora1 = datetime.combine(datai, horai)
        data_hora2 = datetime.combine(dataf, horaf)
        diferenca = data_hora2 - data_hora1
        #intervalo = int(str(diferenca).split(":")[0])
        intervalo =int(diferenca.total_seconds() // 3600)
        horainicialint = int(str(horai).split(":")[0])
        horafinalint = int(str(horaf).split(":")[0])

        if area == 1:
            estacaoaws = []
            #estacaoaws.append('SBJR%2C')
            estacaoaws.append('SBJR%2C')
            estacaoaws.append('SBMI%2C')
            estacaoaws.append('SBES%2C')
            estacaoaws.append('SBME%2C')
            estacaoaws.append('SBFS%2C')
            estacaoaws.append('SBCP%2C')
            estacaoaws.append('SBRJ%2C')
            estacaoaws.append('SBCB%2C')
            estacaoaws.append('SBVT%2C')
            estacaoaws.append('SBPS%2C')
            estacaoaws.append('SBGL%2C')

            estacaoaws.append('SBNT%2C')
            estacaoaws.append('SBMS%2C')
            estacaoaws.append('SBAC%2C')
            estacaoaws.append('SBJE%2C')
            estacaoaws.append('SBPB%2C')
            estacaoaws.append('SBAR%2C')
            estacaoaws.append('SBMO%2C')
            estacaoaws.append('SBRF%2C')
            estacaoaws.append('SBJP%2C')
            estacaoaws.append('SBSG%2C')
            estacaoaws.append('SBFZ%2C')
            estacaoaws.append('SBSL%2C')

            estacaoaws.append('SBTE%2C')
            estacaoaws.append('SBJU%2C')
            estacaoaws.append('SBKG%2C')
            estacaoaws.append('SNRU%2C')
            estacaoaws.append('SBFN%2C')
            estacaoaws.append('SBPL%2C')
            estacaoaws.append('SBPJ%2C')

            # estacaoaws.append('SBAC%2CSBAR%2CSBCB%2CSBCP%2CSBES')
            # estacaoaws.append('SBFS%2CSBFN%2CSBFZ%2CSBGL%2CSBJE%2CSBJP')
            # estacaoaws.append('SBJU%2CSBKG%2CSBME%2CSBMI%2CSBMO%2CSBMS')
            # estacaoaws.append('SBRJ%2CSBPB%2CSBPJ')
            # estacaoaws.append('SBPL%2CSBPS%2CSBRF')
            # estacaoaws.append('SBNT%2CSBSL%2CSBSG')
            # estacaoaws.append('SBTE%2CSBVT%2CSNRU')
        elif area == 2:
            estacaoaws = []
            #estacaoaws.append('SBRD%2C')
            estacaoaws.append('SBRD%2C')
            estacaoaws.append('SBVH%2C')
            estacaoaws.append('SBJI%2C')
            estacaoaws.append('SSKW%2C')
            estacaoaws.append('SBRB%2C')
            estacaoaws.append('SWEI%2C')
            estacaoaws.append('SBCY%2C')
            estacaoaws.append('SBPV%2C')
            estacaoaws.append('SBCZ%2C')
            estacaoaws.append('SBTT%2C')
            estacaoaws.append('SBIZ%2C')

            estacaoaws.append('SWGN%2C')
            estacaoaws.append('SBMA%2C')
            estacaoaws.append('SBCJ%2C')
            estacaoaws.append('SBHT%2C')
            estacaoaws.append('SBTB%2C')
            estacaoaws.append('SBOI%2C')
            estacaoaws.append('SBBE%2C')
            estacaoaws.append('SBMQ%2C')
            estacaoaws.append('SBSN%2C')
            estacaoaws.append('SBSO%2C')
            estacaoaws.append('SBSI%2C')

            estacaoaws.append('SBAT%2C')
            estacaoaws.append('SBIH%2C')
            estacaoaws.append('SWPI%2C')
            estacaoaws.append('SBMY%2C')
            estacaoaws.append('SBTF%2C')
            estacaoaws.append('SBUY%2C')
            estacaoaws.append('SBUA%2C')
            estacaoaws.append('SBEG%2C')
            estacaoaws.append('SBBV%2C')
        elif area == 3:
            estacaoaws = []
            estacaoaws.append(estacao + '%2C')

            # estacaoaws.append('SBRD%2CSBVH%2CSWEI%2CSBUY%2CSBJI%2CSBRB')
            # estacaoaws.append('SSKW%2CSBCY%2CSBPV%2CSBCZ%2CSBTT%2CSBIZ')
            # estacaoaws.append('SWGN%2CSBMA%2CSBCJ%2CSBHT%2CSBTB%2CSBOI')
            # estacaoaws.append('SWPI%2CSBBE%2CSBMQ%2CSBSN%2CSBSO')
            # estacaoaws.append('SBSI%2CSBAT%2CSBIH%2CSBMY%2CSBTF%2CSBUA')
            # estacaoaws.append('SBEG%2CSBBV')
        for k in range(0, len(estacaoaws)):

            for j in range(0, intervalo + 1, 1):

                # datainic = datahini + timedelta(days=j)
                anoi = str(datai)[0:4]
                mesi = str(datai)[5:7]
                diai = str(datai)[8:10]
                # horaii = str(int(horai[0:2])+int(j))
                horaii = str(horainicialint + j)
                datainicio = diai + '/' + mesi + '/' + anoi
                anof = str(datai)[0:4]
                mesf = str(datai)[5:7]
                diaf = str(datai)[8:10]
                # horaff = str(int(horai[0:2])+int(j))

                # url = 'https://redemet.decea.gov.br//api/consulta_automatica/index.php?local=sbbr,sbgl,sbsp&msni=2023041900&data_fim=2023041923&saida_html=SIM'g=metar&data_i

                if tipo == "TAF":
                    url = 'https://api-redemet.decea.mil.br/mensagens/taf/' + estacaoaws[
                        k] + '?api_key=bIV369CxQg0Zc8x0RoQPx75pXCfrBZqGZr1nfi2T' + '&msg=taf&data_ini=' + anoi + mesi + diai + horaii + '&data_fim=' + anof + mesf + diaf + horaii + '&saida_html=SIMhoraii&page_tam=200'
                else:
                    url = 'https://api-redemet.decea.mil.br/mensagens/metar/' + estacaoaws[
                        k] + '?api_key=bIV369CxQg0Zc8x0RoQPx75pXCfrBZqGZr1nfi2T' + '&msg=metar&data_ini=' + anoi + mesi + diai + horaii + '&data_fim=' + anof + mesf + diaf + horaii + '&saida_html=SIMhoraii&page_tam=200'

                print('cheguei 1')
                print(url)
                res = requests.get(url)
                soup = BeautifulSoup(res.content, "lxml")
                s = soup.select('html')[0].text.strip('jQuery1720724027235122559_1542743885014(').strip(')')
                s = s.replace('null', '"placeholder"')
                s = s.replace('- ', ',')
                s = s.replace('\/', '/')
                p = s.split('"mens":')
                print('cheguei 2')
                print(p)

                for i in range(1, len(p), 1):
                    if p[i].find('METAR') > -1:
                        b = 'METAR'
                    else:
                        b = 'SPECI'
                    if p[i].find('SB') > -1:
                        a = p[i][p[i].find('SB'):p[i].find(
                            'SB') + 4]  # or p[i].find('SSKW') > -1 or mensagem1[i].find('SWPI') > -1 or mensagem1[i].find('SWEI') > -1:
                    elif p[i].find('SSKW') > -1:
                        a = 'SSKW'
                    elif p[i].find('SWPI') > -1:
                        a = 'SWPI'
                    elif p[i].find('SWEI') > -1:
                        a = 'SWEI'
                    elif p[i].find('SNRU') > -1:
                        a = 'SNRU'

                    # montalinha = str(i) + ',' + a + ',' + b + ',' + datainicio + ',' + p[i][0:p[i].find('=') + 1]
                    #montalinha = p[i][0:p[i].find('=') + 1]
                    montalinha = p[i][0:p[i].find('}]')]
                    arquivo.append(montalinha)
                    montalinha = montalinha.replace('"', '')
                    f.write("\n" + montalinha)
        f.close()
        return arquivo

    clicou = False
    st.set_page_config(layout="wide")
    
    while True:
        with st.sidebar:
            with st.container(border=True):
                # end_date = datetime.today()
                # start_date = datetime.today()
                tipo = st.radio("Escolha a mensagem", ["Metar", "TAF"], horizontal=True)
                # diain = st.date_input('Dia Inicial:', start_date)
                # diafi = st.date_input('Dia Final:', end_date)
                hoje_zulu = datetime.now(timezone.utc).date()
                agora_zulu = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)

                col1, col2 = st.columns(2)

                with col1:
                    datai = st.date_input("Data Inicial", value=hoje_zulu, format="DD/MM/YYYY")
                    dataf = st.date_input("Data Final", value=hoje_zulu, format="DD/MM/YYYY")

                with col2:
                    horai = st.time_input("Hora Inicial", value=agora_zulu, step=3600, key="hora")
                    horaf = st.time_input("Hora Final", value=agora_zulu, step=3600)

                # col3, col4 = st.columns(2)

                # with col3:
                # area1 = st.checkbox("Área_1",value=True)
                area = st.radio("Escolha a área", ["Área 1", "Área 2", "Estação"], horizontal=True)

                # with col4:
                #    area2 = st.checkbox("Área_2")
                if area == 'Área 1':
                    area = 1
                if area == 'Área 2':
                    area = 2
                if area == 'Estação':
                    estacao = (st.text_input('Escolha a estação:')).upper()
                    # estacao="SBGR"+estacao
                    area = 3

                col5, col6 = st.columns(2)
                with col5:

                    if st.button("Consultar", use_container_width=True):
                        pdf = consulta(tipo, datai, horai, dataf, horaf, area)
                        clicou = True
                        df = pd.read_csv("metarteste.csv")
                        df.to_csv("arquivo_limpo.csv", index=False)
                        df = pd.read_csv("arquivo_limpo.csv")
                        df.drop(columns=["Data", "Mensagem"], inplace=True)
                        df.index = [""] * len(df)
                        #df.columns = [""] * len(df.columns)
                        #df.drop(columns=["Tipo", "Data", "Mensagem"], inplace=True)
                       # pdf_bytes = df_to_pdf_bytes(df)
                       # st.download_button(
                        #   label="Baixar tabela em PDF",
                        #   data=pdf_bytes,
                        #   file_name="dataframe.pdf",
                        #   mime="application/pdf",
                        #   )
                        #st.download_button(
                        #    label="Baixar PDF formatado",
                        #    data=gerar_pdf(df),
                         #   file_name="relatorio.pdf",
                         #   mime="application/pdf"
                       # )

                # st.dataframe(df, use_container_width=True, height=1000,hide_index=True)

                with col6:
                    
                    if area==3:
                            if tipo=="Metar":
                                arquivopdf = str(datai.day) + str(datai.month) + str(datai.year)[2:4] + str(horai)[0:2] + ' METAR AREA ' + estacao
                            else:
                                arquivopdf = str(datai.day) + str(datai.month) + str(datai.year)[2:4] + str(horai)[0:2] + ' TAF AREA ' + estacao


                    else:
                            if tipo == "Metar":
                                if datai.day < 10:
                                    arquivopdf='0'+str(datai.day)+str(datai.month)+str(datai.year)[2:4]+str(horai)[0:2] +'Z TAF AREA '+ str(area) +' CONSULTA REDEMET'
                                else:
                                    
                                    arquivopdf=str(datai.day)+str(datai.month)+str(datai.year)[2:4]+str(horai)[0:2] +'Z TAF AREA '+ str(area) +' CONSULTA REDEMET'
                            else:
                                if datai.day < 10:
                                    arquivopdf='0'+str(datai.day)+str(datai.month)+str(datai.year)[2:4]+str(horai)[0:2] +'Z TAF AREA '+ str(area) +' CONSULTA REDEMET'
                                else:
                                    
                                    arquivopdf=str(datai.day)+str(datai.month)+str(datai.year)[2:4]+str(horai)[0:2] +'Z TAF AREA '+ str(area) +' CONSULTA REDEMET'
                        

                        #st.button("Limpar", disabled=is_locked)
                        #st.button("Salvar pdf", use_container_width=True):
                    
                    
                    if clicou == True:
                            st.download_button(
                                label="Salvar PDF",
                                data=gerar_pdf(df),
                                file_name=arquivopdf+".pdf",
                                mime="application/pdf"
                            )
                    else:
                            st.button("Salvar PDF", use_container_width=True)

        break
    while True:
        
        pdf = consulta(tipo, datai, horai, dataf, horaf, area)
        clicou = True

        df = pd.read_csv("metarteste.csv")
        df.to_csv("arquivo_limpo.csv", index=False)
        df = pd.read_csv("arquivo_limpo.csv")
        df.drop(columns=["Data", "Mensagem"], inplace=True)
        df.index = [""] * len(df)

        if tipo == "Metar" or tipo == "TAF":
    
            if clicou:
                # df = pd.read_csv("metarteste.csv")
                # df.to_csv("arquivo_limpo.csv", index=False)
                # df = pd.read_csv("arquivo_limpo.csv")
    
                # df.index = [""] * len(df)
                # df.columns = [""] * len(df.columns)
    
                if tipo == "Metar":
    
                    #st.dataframe(df, height=1000, hide_index=True)
                    #st.dataframe(df[["Localidade", "Data/hora"]] , hide_index=True)
                    #st.dataframe(df, use_container_width=True,height=1000,hide_index=True)
                    df = df.reset_index(drop=True)
                    #cor_escolhida = {"cor":"lightgreen"}
                    #df_estilizado=df.style.apply(lambda linha: destacar_linha(linha,cor_escolhida),axis=1)
                    junta_audio = {"audio":""}
                    df_estilizado=df.style.apply(lambda linha: destacar_linha(linha,junta_audio),axis=1)
                    
                    st.dataframe(df_estilizado,use_container_width=True,height=1000,hide_index=True)
                    if (junta_audio["audio"]) == "":
                        aaaa=1
                    else:
                        audio(junta_audio["audio"])
                    # st.dataframe(df.set_index(df.columns[0]))
    
                else:
                    st.dataframe(df, use_container_width=True,row_height=80,height=1000,hide_index=True)
    
                # st.table(df, width="stretch")
                html = df.to_html(index=False)
                # convert("arquivo_limpo.csv", "relatorio.pdf", orientation="L", delimiter=";")
                # clicou=False
        
        time.sleep(60) 
        #st.rerun()
           

            

st.set_page_config(
        page_title="Consulta Redemet",
        page_icon="✅",
        layout="wide",
    )
#st.session_state

main()











