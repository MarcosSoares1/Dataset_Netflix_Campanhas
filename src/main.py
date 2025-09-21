import pandas as pd 
import os
import glob

# onde esta o caminho da minha 'raw'
folder_path = 'src\\data\\raw'

#guardar meus arquivos de excel
excel_files = glob.glob(os.path.join(folder_path, '*.xlsx'))

#caso esteja vazio

if not excel_files:
    print( 'Nenhum arquivo compativel')
else: 
    #aqui vou guardar os conteudos dos meus arquivos
    dfs = [] 

    for excel_file in excel_files:

        try: 
            df_temp = pd.read_excel(excel_file) #leitura do arquivo
            
            file_name = os.path.basename(excel_file)
            
            #adicionando uma coluna com o nome de origem 'filename'do arquivo
            df_temp['Origin'] = file_name 

            #criei uma nova coluna para receber dados de localidades
            if 'brasil' in file_name.lower():
                df_temp['Location'] = 'BRA'
            elif 'france' in file_name.lower():
                df_temp['Location'] = 'FRA'
            elif 'italian' in file_name.lower():
                df_temp['Location'] = 'ITA'
              

            # criar uma nova coluna para separar por campanha
            # sempre manter a rastreabilidade e confiabilidade
            df_temp['Campaign'] = df_temp['utm_link'].str.extract(r'utm_campaign=(.*)') # 'utm_link' coluna onde possui a informaçao da campanha
            
            #guardando os dados tratados
            dfs.append(df_temp)

        except Exception as e:
            print(f'Erro ao ler arquivo {excel_file} : {e}')

if dfs:
    # aqui concatena todas as tabelas salvas, no dfs em uma so
    result = pd.concat(dfs, ignore_index=True)

    #agora crio o caminho de saida
    output_file = os.path.join('src','data','ready','curated.xlsx')

    #agora aqui estou usando outro motor de escrita
    writer = pd.ExcelWriter(output_file, engine = 'xlsxwriter')

    result.to_excel(writer, index=False)

    #agora vou salvar para efetivar meu processo de tratamento
    writer._save()

else: 
    print('Nenhuma informação')



