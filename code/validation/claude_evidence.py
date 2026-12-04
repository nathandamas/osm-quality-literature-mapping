# evidence notes: n -> dict(ref, intr, iso, area, warn, cls)  cls = my independent classification
E={}
E[2]=dict(
 ref="Nenhum dado de referência. O texto analisa eventos (banimentos, changesets, discussões no GitHub/fórum): \"13 new accounts ... responsible for 279 changesets had succeeded in deleting large portions of Tel Aviv\" (p2).",
 intr="Só descreve changesets e contas de vândalos (\"13 new accounts ... 279 changesets\", p2); não calcula indicador de qualidade.",
 iso="Nenhum elemento é medido. Trata de vandalismo e governança: \"analyzing the events that led to the implementation of [rate limiting]\" (p1).",
 area="Israel (Tel Aviv) e litorais de \"Lebanon, Turkey, Cyprus, Greece, Egypt, and the Gaza Strip\" (p2).",
 warn="AMBÍGUO: resumo estendido (5 pp.) sobre governança/vandalismo, não avaliação de qualidade. Avalie se 'Intrinsic' e 'Usability' se sustentam.",
 cls=dict(type="Unclassified",fam="Contributor / user profile; Edit & version history",iso="",area="ISR (+ LBN, TUR, CYP, GRC, EGY, PSE)"))
E[3]=dict(
 ref="CORINE Land Cover usado só como camada de contexto, não para medir qualidade: \"the CORINE land cover map ... serves as a second data set\" (p5).",
 intr="Índice de contribuição por célula: \"node quantity, interactivity, semantics, and attractivity\" (p1); variáveis: \"mean number of attributes (MNA), the number of contributing users (NCU), and the mean version number of nodes (MVN)\" (p7).",
 iso="Nenhum elemento ISO avaliado explicitamente; o foco é a dinâmica das contribuições: \"to evaluate the trend of collaborative contributions ... over time and space\" (p16).",
 area="\"the metropolitan area of Stuttgart ... Germany\" (p3).",
 warn="Estudo de padrões de contribuição (e previsão CA-Markov), não de qualidade em si.",
 cls=dict(type="Intrinsic",fam="Contributor / user profile; Edit & version history; Tags & semantics; Feature density & growth",iso="",area="DEU"))
E[4]=dict(
 ref="Nenhum dado de referência para OSM; correlações com fatores externos: \"(GDP), population, urban land area, OSM road length\" (p1).",
 intr="\"two quality indicators, i.e. building count ... and building density\" (p1); grade 1×1 km (p1).",
 iso="Completude, inferida por densidade: \"the OSM building dataset in China was far from being complete\" (p1).",
 area="\"OSM building data in China from 2012 to 2017\" (p1).",
 warn="Resumo de 3 pp. (Abstracts of the ICA). Completude sem referência (intrínseca).",
 cls=dict(type="Intrinsic",fam="Feature density & growth",iso="Completeness",area="CHN"))
E[5]=dict(
 ref="Nenhum dado de referência; o modelo é intrínseco: \"intrinsic factors ... instead of using explicit methods such as comparing with real or reference datasets\" (p1).",
 intr="Confiabilidade do contribuidor a partir de interações implícitas: \"Confirmation\", \"Modification\", \"Deletion\" e \"Stability or time duration of each version\" (p2).",
 iso="Nenhum elemento ISO medido; o resultado é um escore de confiabilidade por usuário: \"a comprehensive spatio-temporal contributor reliability model\" (p1).",
 area="\"ten cities are chosen from various areas of Iran\" (p3), e.g. Tehran, Tabriz, Zahedan.",
 warn="Texto em duas colunas embaralhado no PDF; confira a lista de cidades na Tabela 1 (p3). 'Usability' é discutível: o estudo mede confiabilidade de contribuidores.",
 cls=dict(type="Intrinsic",fam="Contributor / user profile; Edit & version history",iso="",area="IRN"))
E[6]=dict(
 ref="Nenhum dado de referência. Fontes: história da comunidade e \"historical quarterly-snapshot OSM-QA-Tiles for quantifying where and what the corporate editors are editing\" (p5).",
 intr="Edições por objeto, incluindo \"the current version number of the building: ... created (version = 1) or edited an existing object (version > 1)\" (p5); contribuidores corporativos vs. não corporativos (p1).",
 iso="Nenhum elemento ISO medido. Mede a influência de editores corporativos: \"corporations currently have a major impact on road networks\" (p1).",
 area="Global: \"millions of corporate edits have a global footprint\" (p1).",
 warn="AMBÍGUO: análise de comportamento de contribuidores, não avaliação de qualidade. 'Completeness' e AUS/THA como países-foco não aparecem nos trechos lidos; confira.",
 cls=dict(type="Unclassified",fam="Contributor / user profile; Edit & version history",iso="",area="Global"))
E[7]=dict(
 ref="Nenhum dado de referência; abordagem declaradamente intrínseca: \"bei intrinsischen Untersuchungen [werden] keine externen Daten hinzugezogen\" [na abordagem intrínseca, nenhum dado externo é usado] (p2).",
 intr="Critérios: \"Erzeugungsdatum, Datum der letzten Änderung, Anzahl der Versionen und Frequenz der Bearbeitung\" [data de criação, data da última alteração, número de versões, frequência de edição] (p2); \"Analyse der Straßenlängen\" e \"Dichte\" (p4); mudanças de geometria e de tags entre estados (p5).",
 iso="Completude descrita pelo histórico: \"die historische Entwicklung und Vollständigkeit der Daten darzustellen\" [mostrar o desenvolvimento histórico e a completude dos dados] (p4). Lagegenauigkeit [acurácia posicional] só aparece na revisão de literatura (p2), sem ser medida.",
 area="\"Stadt- und Landkreis Karlsruhe\" [cidade e distrito de Karlsruhe], Alemanha (p1, p5).",
 warn="Em alemão. 'Positional accuracy' e 'Logical consistency' na codificação parecem vir da revisão de literatura, não do método; confira.",
 cls=dict(type="Intrinsic",fam="Edit & version history; Temporal currency; Feature density & growth; Tags & semantics; Geometry & morphology",iso="Completeness",area="DEU"))
E[8]=dict(
 ref="Nenhum dado externo. A \"acurácia\" é medida contra a própria classificação do OSM: \"classification accuracy implies the compatibility between our recommendations and the presented classification on the OSM data\" (p8).",
 intr="Regras de associação entre a classe (tag) e relações topológicas com feições vizinhas: \"frequent patterns (in this case topological relations) ... e.g. park contains playground\" (p6); classes como \"forest garden grass meadow park wood\" (p8).",
 iso="Acurácia temática (classificação): \"This research addresses classification appropriateness\" (p1). Consistência lógica não aparece como elemento medido; a topologia é usada como preditor.",
 area="\"We used the OSM data set of Germany\" (p7).",
 warn="A codificação lista 'Contributor' e 'Edit & version history', que não aparecem no método nos trechos lidos; confira.",
 cls=dict(type="Intrinsic",fam="Tags & semantics; Topology & logical rules",iso="Thematic / attribute accuracy",area="DEU"))
E[9]=dict(
 ref="Nenhum dado de referência. Usa declarações de completude da wiki do OSM: \"Extract from the OpenStreetMap wiki page for Abingdon\" e \"Legend for completeness statements\" (p3).",
 intr="Nenhuma família de parâmetro intrínseco no sentido do artigo; o método é raciocínio sobre metadados de completude: \"assess the completeness of spatial databases based on metadata\" (p10).",
 iso="Completude: \"how to assess the completeness of spatial databases based on metadata\" (p10).",
 area="Exemplo ilustrativo: \"Mary is planning vacations in Abingdon, UK\" (p2).",
 warn="AMBÍGUO: artigo de banco de dados (consultas sobre dados incompletos), não avaliação empírica do OSM. Abingdon é só um exemplo. 'Intrinsic' é discutível.",
 cls=dict(type="Unclassified",fam="",iso="Completeness",area="GBR (exemplo)"))
E[10]=dict(
 ref="Nenhum dado de referência; os dados são do próprio OSM: \"uses OSM-derived data, downloaded from Geofabrik and organized into thematic layers\" (p1).",
 intr="Relações topológicas e semântica (tags): \"logical consistency based on the topological relationships between geographic features while considering semantics\" (p1); \"Attribute completeness is computed\" (p1).",
 iso="Consistência lógica: \"internal ... and external ... logical consistency\" (p1). Completude de atributos: \"Attribute completeness is computed to support the use of semantics\" (p1).",
 area="\"six European cities: Athens, Berlin, Paris, Utrecht, Vienna, and Zurich\" (p1).",
 warn="A 'completude' aqui é de atributos (tags preenchidas), não de feições.",
 cls=dict(type="Intrinsic",fam="Tags & semantics; Topology & logical rules",iso="Logical consistency; Completeness (attribute)",area="GRC; DEU; FRA; NLD; AUT; CHE"))
E[11]=dict(
 ref="SEM TEXTO COMPLETO. Pelo resumo do repositório: avalia o OSM pela \"Data Maturity\", com medidas extraídas da proveniência no histórico de edições.",
 intr="(só resumo) Medidas de proveniência a partir do histórico de edições do OSM.",
 iso="(só resumo) Nenhum elemento ISO citado; o conceito é \"maturidade dos dados\" e confiança.",
 area="(só resumo) Não informado no registro.",
 warn="PDF NÃO OBTIDO (Springer, sem cópia aberta no ePrints Soton). Valide só se você tiver o texto; senão, marque em notes 'sem texto' e deixe as colunas Y/N em branco.",
 cls=dict(type="Intrinsic",fam="Edit & version history",iso="",area="(sem texto)"))
E[12]=dict(
 ref="Nenhum dado de referência; usa só o histórico global do OSM: \"a global analysis of the entire history of contributions to the OSM database\" (p2).",
 intr="Curvas de crescimento: eventos são \"sudden increases in the size of the database that greatly exceed growth patterns predicted by the S-shaped curve\" (p4); ações de contribuição: \"deleting objects and modifying their geometries or tags\" (p4).",
 iso="Nenhum elemento ISO medido diretamente. O foco são eventos de produção em massa (mapeamento remoto, importações), por exemplo \"regions in the 'Global South' remain dependent on remote mapping events\" (p1).",
 area="Global (p2).",
 warn="AMBÍGUO: estuda padrões de contribuição, não qualidade. A 'Completeness' da codificação aparece só nas referências (p20); confira.",
 cls=dict(type="Intrinsic",fam="Feature density & growth; Edit & version history; Contributor / user profile",iso="",area="Global"))
E[13]=dict(
 ref="Urban Atlas (GMES): \"a comparison against a reference data set with a high level of accuracy ... the GMESUA data set\" (p10).",
 intr="Nenhum parâmetro intrínseco; o mapa de uso do solo é derivado das tags do OSM por árvore de decisão (p2).",
 iso="Concordância com a referência: \"kappa indices of 91, 79, and 76% agreement for location ... the attributes of the two data sets match at 81, 67, and 65%\" (p2). Isso é acurácia temática/de classificação. Completude, consistência lógica e acurácia posicional só aparecem na revisão de literatura (p4).",
 area="\"land-use patterns in Vienna, Austria\" (p2).",
 warn="O objetivo é produzir um mapa de uso do solo a partir do OSM; a qualidade é medida pela concordância desse mapa com o Urban Atlas.",
 cls=dict(type="Extrinsic",fam="",iso="Thematic / attribute accuracy",area="AUT"))
E[14]=dict(
 ref="Dado oficial: \"the 2023 MAPWORLD dataset China's official authoritative geographic information source—as a benchmark\" (p2).",
 intr="Nenhum parâmetro intrínseco do OSM. Os preditores são socioeconômicos (anuários estatísticos, p6), modelados com \"GWR-SHAP\" (p2) e \"XGBoost-based SHAP\" (p12).",
 iso="Completude: \"evaluation of OSM building completeness across 320 Chinese cities\" (p2).",
 area="\"320 Chinese cities\" (p2).",
 warn="",
 cls=dict(type="Extrinsic",fam="",iso="Completeness",area="CHN"))
E[15]=dict(
 ref="Mapeamento de referência: \"We assumed the OSM collaborative data could complement the reference mappings\" (p1); contexto IBGE/DSG (p4). Confira na seção 2 qual base oficial de Salvador foi usada.",
 intr="Nenhum parâmetro intrínseco no resumo ou na metodologia lidos.",
 iso="\"positional accuracy, thematic accuracy, and completeness\" (p1); \"The completeness of road axes was 82%\" (p1). Consistência lógica só aparece na definição (p2).",
 area="\"The study area is located in Salvador (BA), Brazil\" (p5).",
 warn="A codificação inclui 'Logical consistency'; nos trechos lidos ela só é definida, não medida. Confira.",
 cls=dict(type="Extrinsic",fam="",iso="Completeness; Positional accuracy; Thematic / attribute accuracy",area="BRA"))
E[16]=dict(
 ref="Referência coletada em campo: \"we traveled more than 1,000 km on foot and gathered a few thousand reference features using the Locus GIS app\" (p1).",
 intr="Metadados testados contra a correção dos atributos: \"the number of contributors, versions, and days since the last edit\" (p2), sem correlação significativa.",
 iso="Acurácia de atributos (tema central, p1–2); completude: \"we were only able to match 34.94% of all reference features\" (p2); acurácia posicional: \"average positional errors ranging from 2.63 meters to 4.02 meters\" (p2).",
 area="\"the city of Brno in the Czech Republic\" (p1).",
 warn="AMBÍGUO quanto à abordagem: é extrínseca no núcleo, mas também testa parâmetros intrínsecos contra a referência, o que pode caracterizar Hybrid. A codificação listou só 'Thematic' entre os elementos ISO.",
 cls=dict(type="Hybrid",fam="Contributor / user profile; Edit & version history; Temporal currency; Tags & semantics",iso="Thematic / attribute accuracy; Completeness; Positional accuracy",area="CZE"))
E[17]=dict(
 ref="Não usa dado oficial; a comparação é com dados de mapeadores locais/participantes do curso: \"the number of corresponding buildings are compared to the total number of buildings in the data of the remote and local mapper\" (p4); o próprio artigo nota que nessas áreas \"official data for referential comparison is often not available\" (p2).",
 intr="Nenhum parâmetro intrínseco do histórico; compara mapeadores (remotos vs. local).",
 iso="Acurácia posicional e de forma por distância de Hausdorff: \"provides information about the positional correspondence as well as the similarity of their orientation and shape\" (p5); feições falsamente identificadas/correspondentes (p4), o que se aproxima de completude/comissão.",
 area="\"Kathmandu ... Federal Democratic Republic of Nepal\" (p3).",
 warn="AMBÍGUO: a 'referência' é um conjunto mapeado por voluntários (mapeador local), não um dado autoritativo. Decida se isso conta como Extrinsic.",
 cls=dict(type="Extrinsic",fam="",iso="Positional accuracy; Completeness",area="NPL"))
E[18]=dict(
 ref="Dado autoritativo (a fonte não é nomeada nos trechos lidos): \"compare VGI to an authoritative dataset of the same area\" (p2).",
 intr="Nenhum parâmetro intrínseco.",
 iso="Completude e acurácia posicional (título, p1); \"the matched and unmatched data are distinguished and the accuracy of VGI data has computed\" com buffer incremental (p3).",
 area="\"the case study of Iran, Tehran\" (p2).",
 warn="Confira no PDF qual é a base de referência (provavelmente cartografia oficial de Teerã).",
 cls=dict(type="Extrinsic",fam="",iso="Completeness; Positional accuracy",area="IRN"))
E[19]=dict(
 ref="Corine Land Cover: \"the European Land Cover database titled Corine Land Cover (CLC) as reference data\" (p1).",
 intr="Nenhum parâmetro intrínseco; classes de tags do OSM (landuse etc.) mapeadas para o nível 1 do CLC (p3).",
 iso="Acurácia de classificação: \"A global classification accuracy around 76%\" (p1); cobertura (\"coverage areas' values\", p1) se aproxima de completude.",
 area="\"OpenStreetMap classes over continental Portugal\" (p1).",
 warn="Layout de duas colunas embaralhado no PDF; os números estão no resumo (p1).",
 cls=dict(type="Extrinsic",fam="",iso="Thematic / attribute accuracy; Completeness",area="PRT"))
E[20]=dict(
 ref="SEM TEXTO COMPLETO (o PDF baixado era outro artigo: Kim et al. 2023, Calgary). Pelo resumo do repositório: compara com \"Digital Mapping Technologies Inc.\" e estuda segmentos importados da GeoBase.",
 intr="(só resumo) Linhagem/importações: \"imported road segments from GeoBase\".",
 iso="(só resumo) \"completeness, positional accuracy and attribute accuracy\" (estudo de caso em London, Ontario) e \"semantic accuracy and lineage\" (estudo nacional).",
 area="(só resumo) Canadá (nacional) e London, Ontario. ATENÇÃO: a codificação pôs GBR em countries_iso3, provavelmente confundindo London (Ontário) com Londres (Reino Unido).",
 warn="PDF NÃO OBTIDO. A tese está aberta no repositório da Western University (ir.lib.uwo.ca/etd/4560). O arquivo ica-abs-6-124-2023.pdf da pasta NÃO é este estudo.",
 cls=dict(type="Extrinsic",fam="Edit & version history",iso="Completeness; Positional accuracy; Thematic / attribute accuracy; Lineage",area="CAN"))
E[21]=dict(
 ref="Pontos de validação para o mapa derivado: \"Confusion matrix for a total of 4616 reference/validation points\" (p3).",
 intr="Tags do OSM usadas como rótulos de treino: \"OpenStreetMap tags were translated into land use labels, directly mapping 61.8% of the Union's area\" (p1); \"We addressed varying label noise\" (p1).",
 iso="Acurácia temática do PRODUTO (não do OSM): \"The overall map accuracy is 89%, with class-specific accuracies ranging from 77% to 99%\" (p1).",
 area="\"a contiguous land use map of the European Union as of March 2020\" (p1).",
 warn="AMBÍGUO: data paper que usa o OSM como rótulo de treino. A acurácia medida é do mapa produzido, não do OSM. Decida se isso é avaliação de qualidade do OSM.",
 cls=dict(type="Unclassified",fam="Tags & semantics",iso="Thematic / attribute accuracy (do produto)",area="EU (regional)"))
E[22]=dict(
 ref="Não há comparação de qualidade com referência. Os dados importados (edifícios e endereços do condado) são a matéria do projeto de importação, não uma referência de avaliação.",
 intr="Atividade de contribuidores: \"spatio-temporal user contributions of these target groups to assess the effectiveness of the different outreach techniques for recruitment and retention of OSM contributors\" (p1).",
 iso="Nenhum elemento ISO medido. A completude aparece só na revisão de literatura (\"effects of US Census TIGER/Line import on data completeness [13]\", p2).",
 area="\"A Case Study in Miami\" (p1), Flórida, EUA.",
 warn="AMBÍGUO: estudo sobre crescimento da comunidade e retenção de usuários, não avaliação de qualidade. 'Hybrid' e 'Completeness' são discutíveis.",
 cls=dict(type="Unclassified",fam="Contributor / user profile",iso="",area="USA"))
E[23]=dict(
 ref="Não há comparação sistemática. Bases globais são citadas como possibilidade: \"Microsoft's building footprint data ... provide alternative datasets for assessing OSM data quality\" (p7).",
 intr="Atividade de mapeamento por hashtags (#MissingMaps, #MSF) no ohsome dashboard: \"periods of inactivity alternated with spikes of high mapping activity\" (p3).",
 iso="Completude descrita por categoria: \"low completeness of 'Health and Education'\" (p6). Acurácia posicional e qualidade temporal não aparecem como medidas nos trechos lidos.",
 area="Sudão; \"North Khartoum\" (p9), West Darfur e outras regiões (p3).",
 warn="AMBÍGUO: estudo de adequação do OSM ao alerta precoce, com entrevistas com informantes-chave (p1). Sem método de qualidade formal. 'Hybrid' e 'Positional accuracy' são discutíveis.",
 cls=dict(type="Unclassified",fam="Contributor / user profile; Edit & version history",iso="Completeness",area="SDN"))
E[24]=dict(
 ref="BD TOPO (IGN) como referência para o alvo do treino: \"successfully matched with an homologous object in the BDTOPO® (the French reference database)\" (p4); \"the radial distance as a target quality metric\" (p1).",
 intr="Indicadores geométricos de forma como entradas: \"elg (elongation)\", \"cpc (compactness)\", \"ragl (right-angle)\", \"per (perimeter)\", \"ori (orientation)\", \"grn (granularity)\" (p2–3). Indicadores de vizinhança aparecem só como trabalho futuro (p6).",
 iso="Acurácia posicional/de forma: \"infer comparison-based shape quality (i.e. the radial distance)\" (p1).",
 area="\"Val-de-Marne department in France\" e \"the Gers department\" (p4).",
 warn="Hybrid é defensável: a referência entra no treino e indicadores intrínsecos na predição.",
 cls=dict(type="Hybrid",fam="Geometry & morphology",iso="Positional accuracy",area="FRA"))
E[25]=dict(
 ref="Os edifícios do governo norueguês são o dado a importar, não uma referência de qualidade. O fluxo é \"a hybrid import workflow that combines algorithmic filtering with human assessment using the micro-tasking method\" (p2).",
 intr="Experiência do voluntário como variável: \"how import speed and accuracy is affected by volunteer experience and partitioning of the micro-task\" (p2).",
 iso="Nenhum elemento ISO medido sobre o OSM. A 'accuracy' é a dos voluntários ao decidir sobreposições na importação (p2); completude e acurácia posicional só aparecem na revisão de literatura (p2–3).",
 area="Noruega (dados governamentais noruegueses; autores da NTNU, p2). Confira a área exata do experimento.",
 warn="AMBÍGUO: estudo de método de importação/controle humano (micro-tarefas), não avaliação de qualidade do OSM. 'Hybrid', 'Completeness' e 'Positional' são discutíveis.",
 cls=dict(type="Unclassified",fam="Contributor / user profile",iso="",area="NOR"))
E[26]=dict(
 ref="Referência nova, construída para verificar as previsões: \"Because the OSM-NMJ data did not have corresponding public data, new reference data were required for verification of the predictions\" (p5). Confira na p5 a fonte (provavelmente dados do GSI).",
 intr="\"five trust indicators based on the inherent characteristics of VGI\"; os três significativos são \"versions, users, and tag corrections\" (p2).",
 iso="Acurácia temática (nomes de picos): \"to examine the thematic accuracy of VGI ... the prediction rate of thematic accuracy was very low\" (p2). Acurácia posicional só aparece na revisão (p3).",
 area="\"names of peaks in Japan\" (p1).",
 warn="Hybrid é defensável: indicadores intrínsecos de confiança verificados contra uma referência. A codificação inclui 'Positional accuracy', que não aparece como medida nos trechos lidos.",
 cls=dict(type="Hybrid",fam="Edit & version history; Contributor / user profile; Tags & semantics",iso="Thematic / attribute accuracy",area="JPN"))
E[27]=dict(
 ref="Nenhum dado OSM é comparado com referência. É um questionário às agências: \"41 different organizations across Europe and Greenland ... were invited to take part in a survey\" (p2).",
 intr="Nenhum parâmetro intrínseco.",
 iso="Acurácia posicional só como conclusão sobre as práticas das agências: \"much VGI was acquired with a positional accuracy that ... exceeded the requirements of the nominal data capture scale used by most NMAs\" (p1). Nenhuma medida sobre dados.",
 area="\"23 organizations which arose from 19 countries\" (p2), Europa + Groenlândia. ATENÇÃO: a codificação pôs só GRL em countries_iso3.",
 warn="Estudo de levantamento (survey) com agências nacionais de mapeamento; 'Unclassified' parece adequado. O país codificado (só Groenlândia) está errado.",
 cls=dict(type="Unclassified",fam="",iso="",area="Europa (19 países)"))
E[28]=dict(
 ref="Artigo de revisão; nenhum dado próprio comparado (\"Review\", p1).",
 intr="Discute temas da literatura; por exemplo, \"a large number of registered members does not always imply better data quantity or quality\" (p4).",
 iso="Revisão: trata de vários elementos de qualidade discutidos na literatura, sem medi-los.",
 area="Global (revisão).",
 warn="Revisão de literatura. 'Unclassified' parece adequado; a lista de elementos ISO vem dos estudos revisados, não de uma avaliação própria.",
 cls=dict(type="Unclassified",fam="",iso="",area="Global"))
E[29]=dict(
 ref="Nenhuma referência para os dados do OSM. Um conjunto padrão-ouro de consultas está em desenvolvimento para avaliar o MODELO: \"we are currently developing a comprehensive, gold-standard natural language query dataset\" (p2).",
 intr="Nenhum parâmetro intrínseco de qualidade. O texto menciona o sistema de tags do OSM como barreira para usuários (p1).",
 iso="Nenhum elemento ISO medido sobre o OSM. A avaliação é da saída do modelo: \"validity of the format and the semantic accuracy of the extracted information\" (p2).",
 area="Nenhuma área de estudo; ferramenta de busca genérica (Deutsche Welle). Ouagadougou não aparece no texto extraído.",
 warn="Ferramenta de interface em linguagem natural; não é estudo de qualidade. 'Unclassified' parece adequado. 'Thematic accuracy' e BFA na codificação provavelmente vêm de um exemplo ou figura; confira.",
 cls=dict(type="Unclassified",fam="",iso="",area="(nenhuma)"))
E[30]=dict(
 ref="SEM TEXTO COMPLETO (capítulo Springer fechado; nenhuma cópia aberta no OpenAlex).",
 intr="(sem texto)",
 iso="(sem texto) Pelo título, é análise crítica de produção de geodados e capitalismo de plataforma, não avaliação de qualidade.",
 area="(sem texto) A codificação diz Sudeste Asiático (Tailândia, Singapura).",
 warn="PDF NÃO OBTIDO. Valide só se tiver acesso (biblioteca/CAPES); senão, marque 'sem texto' em notes.",
 cls=dict(type="Unclassified",fam="",iso="",area="(sem texto)"))
E[1]=dict(
 ref="SEM TEXTO COMPLETO (Springer LNCS, fechado). Pelo título e pela continuação publicada (McGough et al. 2024), é um modelo baseado em agentes, sem dados reais de referência.",
 intr="(sem texto) Número e experiência de contribuidores (Lei de Linus) em simulação.",
 iso="(sem texto) A codificação diz 'Positional accuracy'; não é possível confirmar.",
 area="(sem texto) Simulação; sem área real.",
 warn="PDF NÃO OBTIDO. A versão de 2024 (McGough et al., na pasta de referências) é a continuação e pode ajudar, mas não é o mesmo artigo.",
 cls=dict(type="Intrinsic",fam="Contributor / user profile",iso="",area="(simulação)"))
# --- neutral warnings (no verdicts) ---
W={
1:"PDF NÃO OBTIDO. A versão de 2024 (McGough et al., na pasta de referências) é continuação, não o mesmo artigo.",
2:"AMBÍGUO: resumo estendido (5 pp.) sobre vandalismo e governança. Verifique se há avaliação de qualidade.",
3:"Estudo de padrões de contribuição e previsão (CA-Markov). Verifique se algum elemento de qualidade é avaliado.",
4:"Resumo de 3 pp. (Abstracts of the ICA). Completude sem dado de referência.",
5:"PDF em duas colunas com texto embaralhado; confira a lista de cidades na Tabela 1 (p3). O resultado é um escore de confiabilidade por usuário.",
6:"AMBÍGUO: análise de comportamento de editores. Os trechos lidos não mostram completude nem foco em AUS/THA; confira.",
7:"Em alemão. Acurácia posicional e consistência lógica aparecem na revisão de literatura (p2); confira se são medidas no método.",
8:"'Contributor' e 'Edit & version history' não aparecem no método nos trechos lidos; confira.",
9:"AMBÍGUO: artigo de banco de dados (consultas sobre dados incompletos). Abingdon é um exemplo ilustrativo.",
10:"A 'completude' aqui é de atributos (tags preenchidas), não de feições.",
11:"PDF NÃO OBTIDO (sem cópia aberta no ePrints Soton). Sem o texto, marque 'sem texto' em notes.",
12:"AMBÍGUO: estudo de eventos de contribuição. Nos trechos lidos, 'completeness' aparece só nas referências (p20).",
13:"O objetivo é produzir um mapa de uso do solo a partir do OSM; a concordância é medida contra o Urban Atlas.",
14:"",
15:"Consistência lógica aparece definida (p2); confira se é medida. Confira também qual base oficial de Salvador foi usada (seção 2).",
16:"AMBÍGUO quanto à abordagem: núcleo extrínseco, mas também testa metadados intrínsecos contra a referência.",
17:"AMBÍGUO: a 'referência' é um conjunto mapeado por voluntário (mapeador local), não um dado autoritativo.",
18:"A base de referência não é nomeada nos trechos lidos; confira na seção 2.",
19:"PDF em duas colunas com texto embaralhado; os números estão no resumo (p1).",
20:"PDF NÃO OBTIDO. O arquivo ica-abs-6-124-2023.pdf da pasta é OUTRO estudo (Kim et al., Calgary). A tese está aberta em ir.lib.uwo.ca/etd/4560. Atenção: London aqui é London, Ontário.",
21:"AMBÍGUO: data paper que usa tags do OSM como rótulos de treino; a acurácia medida é do mapa produzido.",
22:"AMBÍGUO: estudo sobre crescimento da comunidade e retenção de usuários num projeto de importação.",
23:"AMBÍGUO: estudo de adequação do OSM a alerta precoce, com entrevistas com informantes-chave (p1).",
24:"A referência (BD TOPO) entra só para gerar o alvo do treino; a predição usa só indicadores geométricos.",
25:"AMBÍGUO: estudo de método de importação com controle humano (micro-tarefas).",
26:"A codificação inclui 'Positional accuracy'; nos trechos lidos ela aparece só na revisão de literatura (p3).",
27:"Levantamento (survey) com agências nacionais de mapeamento. Compare a área codificada (só GRL) com os 19 países do texto.",
28:"Artigo de revisão de literatura.",
29:"Ferramenta de interface em linguagem natural. 'Ouagadougou' não aparece no texto extraído.",
30:"PDF NÃO OBTIDO (capítulo Springer fechado). Sem o texto, marque 'sem texto' em notes.",
}
for k,v in W.items(): E[k]['warn']=v
E[20]['area']="(só resumo) Canadá (estudo nacional) e London, Ontário (estudo local)."
E[27]['area']="\"23 organizations which arose from 19 countries\" (p2); convite a organizações \"across Europe and Greenland\" (p2)."
E[20]=dict(
 ref="Banco comercial DMTI: \"The Canadian OSM road networks were found to have comparable accuracy with the tested commercial database (DMTI)\" (p2).",
 intr="Metadados de proveniência do OSM testados contra a qualidade: \"Results of the quality evaluation are compared with associated OSM provenance metadata to examine potential correlations\" (p2); \"no significant relations between OSM accuracy and its editing history\" (p2). Segmentos importados da GeoBase (p53).",
 iso="\"completeness, positional accuracy and attribute accuracy\" (estudo de caso de London, Ontário) e \"semantic accuracy and lineage\" (estudo nacional), p2.",
 area="\"A case study of London, Ontario\" e \"a national study of the Canadian OSM data\" (p2).",
 warn="Tese (95 pp. no PDF). Núcleo extrínseco (DMTI) mais correlação com histórico de edição: verifique se isso conta como Hybrid. Atenção: London aqui é London, Ontário (Canadá).",
 cls=dict(type="Hybrid",fam="Edit & version history",iso="Completeness; Positional accuracy; Thematic / attribute accuracy; Lineage",area="CAN"))
