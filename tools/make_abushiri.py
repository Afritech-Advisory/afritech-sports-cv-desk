# Builds juma-abushiri/index.html (26 Dec 2026) from the scouting report of the same date. English source; French, Brazilian
# Portuguese and Kiswahili are in T below and go into i18n/*.json. Run before tools/build.py.
# No date of birth, photo, fee or representative on the page. No player under 18 is named.
import re, html, json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
j = (ROOT / 'jackson-dwanga/index.html').read_text(encoding='utf-8')
page_css = re.search(r'<head>.*?(<style[^>]*>.*?</style>)', j, re.S).group(1)
logo = re.search(r'<div class="brand">\s*<img src="([^"]+)"', j).group(1)
WA = 'https://wa.me/254723859787?text=Hello%20Afritech%20Sports%2C%20please%20send%20me%20your%20East%20Africa%20watchlist.'
WAL = ''.join(f' data-href-{c}="{u}"' for c, u in {'en': 'https://wa.me/254723859787?text=Hello%20Afritech%20Sports%2C%20please%20send%20me%20your%20East%20Africa%20watchlist.', 'fr': 'https://wa.me/254723859787?text=Bonjour%20Afritech%20Sports%2C%20merci%20de%20m%27envoyer%20votre%20liste%20d%27Afrique%20de%20l%27Est.', 'pt': 'https://wa.me/254723859787?text=Ol%C3%A1%2C%20Afritech%20Sports.%20Gostaria%20de%20receber%20a%20lista%20da%20%C3%81frica%20Oriental.', 'sw': 'https://wa.me/254723859787?text=Habari%20Afritech%20Sports%2C%20naomba%20orodha%20yenu%20ya%20vipaji%20vya%20Afrika%20Mashariki.'}.items())
T = [tuple(x.split(' | ')) for x in '''Scouting dashboard · 26 December 2026 | Tableau de scouting · 26 décembre 2026 | Painel de scouting · 26 de dezembro de 2026 | Dashibodi ya uskauti · 26 Desemba 2026
Player CV | CV du joueur | CV do jogador | CV ya mchezaji
Left-footed winger · Young Africans · Tanzania under-20 · aged 18 | Ailier, pied gauche · Young Africans · Tanzanie U20 · 18 ans | Ponta canhoto · Young Africans · Seleção sub-20 da Tanzânia · 18 anos | Winga wa mguu wa kushoto · Young Africans · Tanzania U20 · miaka 18
Plays on either wing. Our view: best on the right, coming inside onto his left foot | Joue sur les deux ailes. Notre avis : meilleur à droite, quand il rentre sur son pied gauche | Joga nas duas pontas. Nossa avaliação: rende mais pela direita, cortando para a perna esquerda | Hucheza pande zote mbili. Maoni yetu: hung'ara zaidi kulia, akiingia ndani kwa mguu wa kushoto
A left-footer who takes on full-backs and scored in a semi-final. Palmeiras of Brazil have agreed a trial with his club for early 2027. | Un gaucher qui défie les latéraux et a marqué en demi-finale. Palmeiras, au Brésil, a convenu avec son club d'une période d'essai début 2027. | Um canhoto que encara os laterais e fez gol em semifinal. O Palmeiras acertou com o clube dele um período de testes no início de 2027. | Mchezaji wa mguu wa kushoto anayewakabili mabeki wa pembeni na aliyefunga katika nusu fainali. Palmeiras ya Brazil imekubaliana na klabu yake kumpa majaribio mwanzoni mwa 2027.
An 18-year-old with two league awards and a Champions League goal, due for a trial with Palmeiras under-20s in early 2027. After that he needs regular senior minutes. | Un joueur de 18 ans, deux distinctions du championnat et un but en Ligue des champions, attendu à l'essai avec les U20 de Palmeiras début 2027. Ensuite, il lui faudra jouer régulièrement chez les seniors. | Um jogador de 18 anos com dois prêmios na liga e um gol na Liga dos Campeões, que fará testes no sub-20 do Palmeiras no início de 2027. Depois, precisa jogar com regularidade no profissional. | Mchezaji wa miaka 18 mwenye tuzo mbili za ligi na bao la Ligi ya Mabingwa, anayetarajiwa kufanya majaribio na U20 ya Palmeiras mwanzoni mwa 2027. Baada ya hapo anahitaji kucheza mara kwa mara katika timu ya wakubwa.
A Palmeiras scout noticed you on video of Tanzania's under-17 team. The trial is the moment to show how well you play for the team. | Un recruteur de Palmeiras t'a repéré sur une vidéo des U17 de Tanzanie. L'essai est le moment de montrer à quel point tu joues pour l'équipe. | Um olheiro do Palmeiras notou você em um vídeo da seleção sub-17 da Tanzânia. O período de testes é a hora de mostrar como você joga para a equipe. | Skauti wa Palmeiras alikuona kwenye video ya timu ya Tanzania ya U17. Majaribio ni wakati wa kuonyesha jinsi unavyoichezea timu.
Two goals on the way to the final helped Tanzania's under-20s qualify for Ghana 2027. | Deux buts sur la route de la finale ont aidé la Tanzanie à se qualifier pour la CAN U20 2027 au Ghana. | Dois gols no caminho até a final ajudaram a Tanzânia a se classificar para a Copa Africana de Nações Sub-20 de 2027, em Gana. | Mabao mawili kuelekea fainali yaliisaidia Tanzania U20 kufuzu kwenda Ghana 2027.
For clubs | Pour les clubs | Para clubes | Kwa klabu
For scouts and agents | Pour les recruteurs et agents | Para olheiros e agentes | Kwa maskauti na mawakala
For Juma and family | Pour Juma et sa famille | Para Juma e família | Kwa Juma na familia
For the federation | Pour la fédération | Para a federação | Kwa shirikisho
He was one of only three players to score in both the group stage and a semi-final at the 2026 CECAFA under-20 qualifiers. | Il est l'un des trois seuls joueurs à avoir marqué en phase de groupes et en demi-finale des éliminatoires U20 de la CECAFA 2026. | Foi um dos únicos três jogadores a marcar na fase de grupos e na semifinal das eliminatórias sub-20 da CECAFA de 2026. | Alikuwa mmoja wa wachezaji watatu pekee waliofunga katika hatua ya makundi na nusu fainali za kufuzu za CECAFA U20 2026.
His semi-final goal came straight from a corner. | Son but en demi-finale est venu directement d'un corner. | O gol da semifinal saiu direto de um escanteio. | Bao lake la nusu fainali lilitokana na kona iliyoingia moja kwa moja.
Best suited to under-20 teams of professional clubs and first-team squads in established African top flights. | Profil adapté aux équipes U20 de clubs professionnels et aux effectifs de bonnes premières divisions africaines. | Perfil indicado para equipes sub-20 de clubes profissionais e elencos de ligas africanas consolidadas. | Anafaa zaidi timu za U20 za klabu za kulipwa na vikosi vya kwanza vya ligi kuu imara za Afrika.
League Player of the Month for October 2025 and Best Young Player for 2025/26. | Joueur du mois du championnat en octobre 2025 et meilleur jeune 2025/26. | Jogador do mês da liga em outubro de 2025 e melhor jovem de 2025/26. | Mchezaji bora wa mwezi Oktoba 2025 na mchezaji bora chipukizi wa msimu 2025/26.
Three-year contract with Young Africans from July 2026. | Contrat de trois ans avec Young Africans depuis juillet 2026. | Contrato de três anos com o Young Africans desde julho de 2026. | Mkataba wa miaka mitatu na Young Africans tangu Julai 2026.
If the trial goes well, Palmeiras would buy a percentage of his rights, with an option on more. | Si l'essai est concluant, Palmeiras achèterait un pourcentage de ses droits, avec une option sur une part plus grande. | Se for aprovado, o Palmeiras compraria um percentual dos direitos, com opção de ampliar essa fatia. | Akifaulu majaribio, Palmeiras ingenunua asilimia ya haki zake, ikiwa na nafasi ya kuongeza sehemu hiyo.
Three African players have already gone from a trial to a contract at Palmeiras. | Trois joueurs africains sont déjà passés de l'essai au contrat à Palmeiras. | Três jogadores africanos já passaram do teste ao contrato no Palmeiras. | Wachezaji watatu wa Afrika tayari wametoka majaribio hadi mkataba Palmeiras.
In August your coach asked you to play for the team first. He also spoke of your great talent and said you will grow if you do. | En août, ton entraîneur t'a demandé de jouer d'abord pour l'équipe. Il a aussi parlé de ton grand talent et dit que tu progresseras ainsi. | Em agosto, seu técnico pediu que você jogasse primeiro para a equipe. Ele também falou do seu grande talento e disse que assim você vai crescer. | Mwezi Agosti kocha wako alikuomba uichezee timu kwanza. Pia alizungumzia kipaji chako kikubwa na kusema utakua ukifanya hivyo.
Arrive fit and rested, and agree the calendar with your club and the national team. | Arrive en forme et reposé, et fixe le calendrier avec ton club et la sélection. | Chegue em forma e descansado, e combine o calendário com o clube e a seleção. | Fika ukiwa fiti na umepumzika, na kubaliana ratiba na klabu yako na timu ya taifa.
He started the semi-final and forced a fine save from a free-kick in the final. | Il a débuté la demi-finale et obligé le gardien à un bel arrêt sur coup franc en finale. | Foi titular na semifinal e, na final, obrigou o goleiro a fazer grande defesa em cobrança de falta. | Alianza nusu fainali na kumlazimisha kipa kuokoa vizuri mpira wa adhabu katika fainali.
He is young enough for the Under-20 Africa Cup of Nations in Ghana, from 14 March 2027. | Il a l'âge requis pour la CAN U20 au Ghana, à partir du 14 mars 2027. | Tem idade para a Copa Africana de Nações Sub-20 em Gana, a partir de 14 de março de 2027. | Umri wake unamruhusu kucheza AFCON U20 nchini Ghana, kuanzia 14 Machi 2027.
Follow the trial in February 2027 and his next ten club matches. | Suivre l'essai de février 2027 et ses dix prochains matchs en club. | Acompanhar os testes em fevereiro de 2027 e os próximos dez jogos pelo clube. | Fuatilia majaribio ya Februari 2027 na mechi zake kumi zijazo za klabu.
Scouts: watch him in Ghana from 14 March 2027, if selected. Agents: plan senior minutes for after the February trial. | Recruteurs : le voir au Ghana à partir du 14 mars 2027, s'il est retenu. Agents : prévoir du temps de jeu chez les seniors après l'essai de février. | Olheiros: observá-lo em Gana a partir de 14 de março de 2027, se convocado. Agentes: planejar minutos no profissional para depois dos testes de fevereiro. | Maskauti: mtazameni Ghana kuanzia 14 Machi 2027, akiteuliwa. Mawakala: pangeni dakika za timu ya wakubwa baada ya majaribio ya Februari.
Release the ball a touch earlier near the box, starting with the trial in February. | Lâche le ballon un peu plus tôt près de la surface, dès l'essai de février. | Solte a bola um pouco antes perto da área, já nos testes de fevereiro. | Achia mpira mapema kidogo karibu na boksi, kuanzia majaribio ya Februari.
Keep him central to the under-20 plan for Ghana, from 14 March 2027. | Le garder au cœur du projet U20 pour le Ghana, à partir du 14 mars 2027. | Mantê-lo como peça central do sub-20 para Gana, a partir de 14 de março de 2027. | Mbakishe kuwa nguzo ya mpango wa U20 kwa Ghana, kuanzia 14 Machi 2027.
confirmed goals since October 2025 | buts confirmés depuis octobre 2025 | gols confirmados desde outubro de 2025 | mabao yaliyothibitishwa tangu Oktoba 2025
of Fountain Gate's 25 league goals came with his goal or assist (25 is Wikipedia's count) | des 25 buts de Fountain Gate en championnat marqués ou offerts par lui (total de 25 selon Wikipédia) | dos 25 gols do Fountain Gate na liga saíram de gol ou assistência dele (total de 25 segundo a Wikipédia) | ya mabao 25 ya Fountain Gate katika ligi yalitokana na bao au pasi yake (jumla ya 25 ni ya Wikipedia)
defeats in the five league matches where the official pages show his goal or assist | défaite dans les cinq matchs où les feuilles officielles montrent son but ou sa passe décisive | derrotas nos cinco jogos em que as páginas oficiais mostram gol ou assistência dele | vichapo katika mechi tano ambazo kurasa rasmi zinaonyesha bao au pasi yake ya bao
league awards for 2025/26 | distinctions du championnat 2025/26 | prêmios da liga em 2025/26 | tuzo za ligi msimu wa 2025/26
Message us for our East Africa watchlist | Écrivez-nous pour recevoir notre liste d'Afrique de l'Est | Fale com a gente e receba nossa lista da África Oriental | Tuandikie upate orodha yetu ya vipaji vya Afrika Mashariki
His route | Son parcours | Trajetória | Safari yake
His record | Ses matchs | Números | Rekodi yake
Trial | Essai | Testes | Majaribio
Sources | Sources | Fontes | Vyanzo
From Fountain Gate to a trial at Palmeiras | De Fountain Gate à un essai à Palmeiras | Do Fountain Gate aos testes no Palmeiras | Kutoka Fountain Gate hadi majaribio Palmeiras
A school football scholarship, league minutes at 17, then a Palmeiras scout who saw him on video. | Une bourse de football à l'école, du temps de jeu en championnat à 17 ans, puis un recruteur de Palmeiras qui l'a vu en vidéo. | Uma bolsa escolar de futebol, minutos na liga aos 17 anos e, depois, um olheiro do Palmeiras que o viu em vídeo. | Ufadhili wa shule kwa ajili ya soka, dakika za ligi akiwa na miaka 17, kisha skauti wa Palmeiras aliyemwona kwenye video.
Future Star academy, Arusha | Académie Future Star, Arusha | Academia Future Star, Arusha | Kituo cha Future Star, Arusha
His first football school. | Sa première école de football. | Sua primeira escola de futebol. | Shule yake ya kwanza ya soka.
Fountain Gate | Fountain Gate | Fountain Gate | Fountain Gate
A school scholarship for his football, then the first team. | Une bourse scolaire grâce au football, puis l'équipe première. | Bolsa escolar pelo futebol e, depois, o time principal. | Ufadhili wa masomo kwa sababu ya soka, kisha kikosi cha kwanza.
Young Africans, July 2026 | Young Africans, juillet 2026 | Young Africans, julho de 2026 | Young Africans, Julai 2026
A three-year contract, after talks with Genk of Belgium did not advance. | Un contrat de trois ans, après des discussions avec Genk, en Belgique, restées sans suite. | Contrato de três anos, depois que as conversas com o Genk, da Bélgica, não avançaram. | Mkataba wa miaka mitatu, baada ya mazungumzo na Genk ya Ubelgiji kutofika mbali.
Palmeiras, February 2027 | Palmeiras, février 2027 | Palmeiras, fevereiro de 2027 | Palmeiras, Februari 2027
A trial with the under-20s. He remains a Young Africans player. | Un essai avec les U20. Il reste joueur de Young Africans. | Período de testes no sub-20. Ele continua sendo jogador do Young Africans. | Majaribio na kikosi cha U20. Anabaki kuwa mchezaji wa Young Africans.
Goals for club and country | Des buts en club et en sélection | Gols pelo clube e pela seleção | Mabao kwa klabu na taifa
Newest first. Only matches where an official record or a match report confirms his part. | Du plus récent au plus ancien. Uniquement les matchs où un document officiel ou un compte rendu confirme son rôle. | Do mais recente ao mais antigo. Só jogos em que um registro oficial ou uma reportagem confirma a participação. | Mpya kwanza. Ni mechi ambazo rekodi rasmi au ripoti ya mechi inathibitisha mchango wake.
21 October 2026 | 21 octobre 2026 | 21 de outubro de 2026 | 21 Oktoba 2026
Goal in the 82nd minute. His club became the first into the CAF Champions League group stage. | But à la 82e minute. Son club est le premier qualifié pour la phase de groupes de la Ligue des champions de la CAF. | Gol aos 82 minutos. O clube foi o primeiro a chegar à fase de grupos da Liga dos Campeões da CAF. | Bao dakika ya 82. Klabu yake ilikuwa ya kwanza kuingia hatua ya makundi ya Ligi ya Mabingwa Afrika.
24 September 2026 | 24 septembre 2026 | 24 de setembro de 2026 | 24 Septemba 2026
Final of the CECAFA under-20 qualifiers, lost on penalties. His free-kick forced a fine save. | Finale des éliminatoires U20 de la CECAFA, perdue aux tirs au but. Son coup franc a obligé le gardien à un bel arrêt. | Final das eliminatórias sub-20 da CECAFA, perdida nos pênaltis. A falta cobrada por ele exigiu grande defesa. | Fainali ya kufuzu ya CECAFA U20, Tanzania ilipoteza kwa mikwaju ya penalti. Mpira wake wa adhabu uliokolewa vizuri na kipa.
22 September 2026 | 22 septembre 2026 | 22 de setembro de 2026 | 22 Septemba 2026
Semi-final. He scored straight from a corner and Tanzania qualified for the Under-20 Africa Cup of Nations. | Demi-finale. Il a marqué directement sur corner et la Tanzanie s'est qualifiée pour la CAN U20. | Semifinal. Fez um gol olímpico e a Tanzânia se classificou para a Copa Africana de Nações Sub-20. | Nusu fainali. Alifunga moja kwa moja kutoka kona na Tanzania ikafuzu AFCON U20.
15 September 2026 | 15 septembre 2026 | 15 de setembro de 2026 | 15 Septemba 2026
Tanzania's second goal, in the first half. | Deuxième but de la Tanzanie, en première période. | Segundo gol da Tanzânia, no primeiro tempo. | Bao la pili la Tanzania, kipindi cha kwanza.
2025/26 league season | Championnat 2025/26 | Temporada 2025/26 da liga | Msimu wa ligi 2025/26
Two goals and three assists on official match pages; Mwanaspoti reports four assists. | Deux buts et trois passes décisives sur les feuilles officielles ; Mwanaspoti en annonce quatre. | Dois gols e três assistências nas páginas oficiais dos jogos; o Mwanaspoti registra quatro assistências. | Mabao mawili na pasi tatu za mabao kwenye kurasa rasmi za mechi; Mwanaspoti linaripoti pasi nne.
His game | Son jeu | O jogo dele | Mchezo wake
Dribbling and delivery lead the way | Le dribble et la qualité de centre en tête | Drible e cruzamento são os destaques | Chenga na krosi ndizo nguzo zake
How to read: a longer slice is a higher grade out of 10, from 4 at the centre to 8 at the edge. The dashed ring is 7. Match each number to the list. | Lecture : plus la part est longue, plus la note sur 10 est élevée, de 4 au centre à 8 au bord. Le cercle en pointillés est à 7. Chaque numéro renvoie à la liste. | Como ler: quanto maior a fatia, maior a nota de 0 a 10, de 4 no centro a 8 na borda. O círculo tracejado marca 7. Cada número corresponde à lista. | Jinsi ya kusoma: kipande kirefu kina alama ya juu kati ya 10, kuanzia 4 katikati hadi 8 pembeni. Duara la vistari ni 7. Linganisha kila namba na orodha.
Early signal: graded by Afritech Sports on 26 December 2026 against African under-20 and league players, from official records, press reports and our September report. Full matches are the next review. | Premier signal : notes d'Afritech Sports du 26 décembre 2026, par rapport aux joueurs africains U20 et de championnat, d'après les documents officiels, la presse et notre rapport de septembre. Les matchs complets seront l'étape suivante. | Sinal inicial: notas da Afritech Sports de 26 de dezembro de 2026, em comparação com jogadores africanos sub-20 e de ligas locais, com base em registros oficiais, imprensa e nosso relatório de setembro. A próxima revisão usará jogos completos. | Ishara ya awali: alama za Afritech Sports za 26 Desemba 2026, zikilinganishwa na wachezaji wa Afrika wa U20 na wa ligi, kutoka rekodi rasmi, ripoti za habari na ripoti yetu ya Septemba. Mechi kamili ndizo tathmini inayofuata.
Technique leads the four areas | La technique en tête des quatre domaines | A técnica lidera as quatro áreas | Ufundi unaongoza maeneo manne
One against one and delivery lead | Un contre un et centres en tête | Um contra um e cruzamentos lideram | Mmoja kwa mmoja na krosi zinaongoza
Technical | Technique | Técnica | Ufundi
Tactical | Tactique | Tática | Mbinu
Physical | Physique | Física | Mwili
Mental | Mental | Mental | Akili
Acceleration | Accélération | Aceleração | Kasi ya kuanza
One against one | Un contre un | Um contra um | Mmoja kwa mmoja
Carrying the ball | Conduite de balle | Condução de bola | Kuendesha mpira
Crossing and delivery | Centres et coups de pied arrêtés | Cruzamentos e bola parada | Krosi na mipira iliyokufa
Decisions near goal | Choix près du but | Decisões perto do gol | Maamuzi karibu na goli
Creating chances | Création d'occasions | Criação de chances | Kutengeneza nafasi
Movement without the ball | Déplacements sans ballon | Movimentação sem a bola | Kucheza bila mpira
Finishing | Finition | Finalização | Umaliziaji
Defensive work | Travail défensif | Trabalho defensivo | Kazi ya ulinzi
Unpredictability | Imprévisibilité | Imprevisibilidade | Kushtukiza
Next review | À évaluer | A avaliar | Tathmini ijayo
Where he fits | Où il s'intègre | Onde ele se encaixa | Anapofaa
A right winger in a front three | Ailier droit dans une attaque à trois | Ponta-direita em um ataque com três | Winga wa kulia katika safu ya washambuliaji watatu
At Palmeiras: the club's analysis praises his speed, dribbling and finishing, and its under-20s scored 50 goals in 24 games to win the 2026 São Paulo state title. | À Palmeiras : l'analyse du club souligne sa vitesse, son dribble et sa finition, et ses U20 ont marqué 50 buts en 24 matchs pour remporter le championnat de l'État de São Paulo 2026. | No Palmeiras: a análise do clube destaca velocidade, drible e finalização, e o sub-20 fez 50 gols em 24 jogos para conquistar o Paulista de 2026. | Palmeiras: tathmini ya klabu inasifu kasi, chenga na umaliziaji wake, na U20 yao ilifunga mabao 50 katika mechi 24 na kutwaa ubingwa wa jimbo la São Paulo 2026.
Teams that attack space quickly and want width on both sides. | Les équipes qui attaquent vite les espaces et veulent de la largeur des deux côtés. | Equipes que atacam o espaço com velocidade e querem amplitude dos dois lados. | Timu zinazoshambulia nafasi kwa haraka na zinazotaka upana pande zote mbili.
Coaches who give a young winger freedom wide and clear rules near the box. | Les entraîneurs qui laissent un jeune ailier libre sur le côté, avec des consignes claires près de la surface. | Técnicos que dão liberdade ao jovem ponta pelos lados e regras claras perto da área. | Makocha wanaompa winga kijana uhuru pembeni na kanuni wazi karibu na boksi.
Sides that value set pieces: he scored from a corner and tested the goalkeeper from a free-kick. | Les équipes qui valorisent les coups de pied arrêtés : il a marqué sur corner et inquiété le gardien sur coup franc. | Times que valorizam a bola parada: marcou de escanteio e obrigou o goleiro a trabalhar em cobrança de falta. | Timu zinazothamini mipira iliyokufa: alifunga kwa kona na kumjaribu kipa kwa mpira wa adhabu.
The trial at Palmeiras | L'essai à Palmeiras | Os testes no Palmeiras | Majaribio Palmeiras
What has been agreed | Ce qui est convenu | O que está acertado | Kilichokubaliwa
He is expected in early February 2027, according to ge.globo and UOL. Xtra 90 alone reports his club saying the end of December. | Il est attendu début février 2027, selon ge.globo et UOL. Xtra 90 est seul à rapporter que son club parlait de la fin décembre. | Ele é esperado no início de fevereiro de 2027, segundo o ge.globo e o UOL. Só o Xtra 90 relata que o clube dele falou em fim de dezembro. | Anatarajiwa mwanzoni mwa Februari 2027, kwa mujibu wa ge.globo na UOL. Ni Xtra 90 pekee inayoripoti klabu yake ikitaja mwisho wa Desemba.
His visa has been issued. | Son visa a été délivré. | O visto já foi emitido. | Viza yake imetolewa.
He is due to play for the under-20s in an unofficial competition. | Il doit jouer avec les U20 dans une compétition non officielle. | Ele deve disputar uma competição não oficial com o sub-20. | Anatarajiwa kucheza na U20 katika mashindano yasiyo rasmi.
Separately, FIFA's rules allow a trial of up to eight weeks per season with one club for players aged 21 and under. No length has been announced for this one. | Par ailleurs, les règles de la FIFA autorisent un essai de huit semaines maximum par saison dans un même club pour les joueurs de 21 ans et moins. Aucune durée n'a été annoncée pour celui-ci. | À parte, as regras da FIFA permitem testes de até oito semanas por temporada em um mesmo clube para jogadores de até 21 anos. A duração deste período não foi anunciada. | Kando na hayo, kanuni za FIFA zinaruhusu majaribio ya hadi wiki nane kwa msimu katika klabu moja kwa wachezaji wa miaka 21 na chini. Muda wa majaribio haya haujatangazwa.
Where the facts come from | D'où viennent les informations | De onde vêm as informações | Taarifa zimetoka wapi
Opened on 26 December 2026. | Consultées le 26 décembre 2026. | Consultadas em 26 de dezembro de 2026. | Zilifunguliwa 26 Desemba 2026.
Who else should you be watching in East Africa? | Qui d'autre suivre en Afrique de l'Est ? | Quem mais vale acompanhar na África Oriental? | Nani mwingine wa kufuatilia Afrika Mashariki?
Tell us the position and age group you need, and we will send you our East Africa watchlist. | Dites-nous le poste et la tranche d'âge recherchés, et nous vous enverrons notre liste d'Afrique de l'Est. | Diga a posição e a faixa etária que procura e enviaremos nossa lista da África Oriental. | Tuambie nafasi na umri unaohitaji, nasi tutakutumia orodha yetu ya Afrika Mashariki.
Produced by Afritech Sports Technology and Innovation Group Limited. | Réalisé par Afritech Sports Technology and Innovation Group Limited. | Produzido por Afritech Sports Technology and Innovation Group Limited. | Imetayarishwa na Afritech Sports Technology and Innovation Group Limited.
READY TO BE SEEN | PRÊT À ÊTRE VU | PRONTO PARA SER VISTO | TAYARI KUONEKANA
MONITOR | SUIVRE | MONITORAR | FUATILIA
DEVELOP FIRST | DÉVELOPPER D'ABORD | DESENVOLVER PRIMEIRO | KUZA KWANZA
WATCHLIST | LISTE DE SUIVI | LISTA DE OBSERVAÇÃO | ORODHA YA UFUATILIAJI
Clubs | Clubs | Clubes | Klabu
Scouts & agents | Recruteurs et agents | Olheiros e agentes | Maskauti na mawakala
Player & family | Joueur et famille | Jogador e família | Mchezaji na familia
Federation | Fédération | Federação | Shirikisho
Next step | Prochaine étape | Próximo passo | Hatua inayofuata
Our report of 20 September 2026 named him among Tanzania's scorers and wingers at the under-20 qualifiers. | Notre rapport du 20 septembre 2026 le citait parmi les buteurs et les ailiers de la Tanzanie aux éliminatoires U20. | Nosso relatório de 20 de setembro de 2026 citou o jogador entre os goleadores e pontas da Tanzânia nas eliminatórias sub-20. | Ripoti yetu ya 20 Septemba 2026 ilimtaja kati ya wafungaji na mawinga wa Tanzania katika mechi za kufuzu za U20.
We review him again at the Under-20 Africa Cup of Nations and update his grade by 26 March 2027. | Nous le réévaluerons à la CAN U20 et mettrons sa note à jour d'ici le 26 mars 2027. | Vamos reavaliá-lo na Copa Africana de Nações Sub-20 e atualizar a nota até 26 de março de 2027. | Tutamtathmini tena katika AFCON U20 na kusasisha alama yake kufikia 26 Machi 2027.
Also written Djuma Abushiri and Juma Aushiri; known at home as Chuga Boy. | Aussi écrit Djuma Abushiri et Juma Aushiri ; surnommé Chuga Boy dans son pays. | Também grafado Djuma Abushiri e Juma Aushiri; conhecido em seu país como Chuga Boy. | Pia huandikwa Djuma Abushiri na Juma Aushiri; nyumbani hujulikana kama Chuga Boy.
For East African academies: Palmeiras' scout first saw him on video. Film your full matches, name your players and keep the files ready to share. | Pour les académies d'Afrique de l'Est : le recruteur de Palmeiras l'a d'abord vu en vidéo. Filmez vos matchs complets, nommez vos joueurs et gardez les fichiers prêts à partager. | Para academias da África Oriental: o olheiro do Palmeiras o viu primeiro em vídeo. Filmem os jogos completos, identifiquem os jogadores e deixem os arquivos prontos para compartilhar. | Kwa vituo vya soka vya Afrika Mashariki: skauti wa Palmeiras alimwona kwanza kwenye video. Rekodi mechi kamili, taja wachezaji wako na uweke faili tayari kushirikiwa.
Three wingers, and the only three players to score in both rounds | Trois ailiers, seuls joueurs à avoir marqué lors de ces deux phases | Três pontas, os únicos jogadores a marcar nas duas fases | Mawinga watatu, wachezaji pekee waliofunga katika hatua zote mbili
How to read: each dot is one goal at the 2026 CECAFA under-20 qualifiers. Same position: the three scoring wingers named in our September report. Goals counted from Wikipedia's list. | Lecture : chaque point est un but aux éliminatoires U20 de la CECAFA 2026. Même poste : les trois ailiers buteurs cités dans notre rapport de septembre. Buts comptés d'après la liste de Wikipédia. | Como ler: cada ponto é um gol nas eliminatórias sub-20 da CECAFA de 2026. Mesma posição: os três pontas goleadores citados em nosso relatório de setembro. Gols contados na lista da Wikipédia. | Jinsi ya kusoma: kila nukta ni bao moja katika mechi za kufuzu za CECAFA U20 2026. Nafasi ileile: mawinga watatu waliofunga na kutajwa katika ripoti yetu ya Septemba. Mabao yamehesabiwa kutoka orodha ya Wikipedia.
Group | Groupe | Grupo | Kundi
Semi-final | Demi-finale | Semifinal | Nusu fainali
A Tanzania team-mate, winger | Un coéquipier en sélection, ailier | Um companheiro de seleção, ponta | Mchezaji mwenzake wa Tanzania, winga
Benchmark radar not produced due to insufficient verified comparative data. | Radar comparatif non produit, faute de données comparatives vérifiées suffisantes. | Radar comparativo não produzido por falta de dados comparativos verificados. | Rada ya ulinganisho haikutengenezwa kwa kukosa takwimu za kutosha zilizothibitishwa.
Official video | Vidéos officielles | Vídeos oficiais | Video rasmi
Richard Okello, Uganda | Richard Okello, Ouganda | Richard Okello, Uganda | Richard Okello, Uganda
Player feature (Azam TV) | Portrait du joueur (Azam TV) | Perfil do jogador (Azam TV) | Makala ya mchezaji (Azam TV)
Tanzania–Burundi (Azam TV) | Tanzanie–Burundi (Azam TV) | Tanzânia–Burundi (Azam TV) | Tanzania–Burundi (Azam TV)
Tanzania–Rwanda (CECAFA) | Tanzanie–Rwanda (CECAFA) | Tanzânia–Ruanda (CECAFA) | Tanzania–Rwanda (CECAFA)'''.split('\n')]
EN = {}
for r in T:
    assert len(r) == 4, r
    EN[r[0]] = r
def t(s):
    assert s in EN, s
    return html.escape(s, quote=False)
AUD0 = {
 'clubs': ('MONITOR', "A left-footer who takes on full-backs and scored in a semi-final. Palmeiras of Brazil have agreed a trial with his club for early 2027.", 'For clubs',
   ['He was one of only three players to score in both the group stage and a semi-final at the 2026 CECAFA under-20 qualifiers.', 'His semi-final goal came straight from a corner.', 'Best suited to under-20 teams of professional clubs and first-team squads in established African top flights.'], "Follow the trial in February 2027 and his next ten club matches."),
 'agents': ('DEVELOP FIRST', 'An 18-year-old with two league awards and a Champions League goal, due for a trial with Palmeiras under-20s in early 2027. After that he needs regular senior minutes.', "For scouts and agents",
   ['League Player of the Month for October 2025 and Best Young Player for 2025/26.', 'Three-year contract with Young Africans from July 2026.', 'If the trial goes well, Palmeiras would buy a percentage of his rights, with an option on more.'], "Scouts: watch him in Ghana from 14 March 2027, if selected. Agents: plan senior minutes for after the February trial."),
 'family': ('READY TO BE SEEN', "A Palmeiras scout noticed you on video of Tanzania's under-17 team. The trial is the moment to show how well you play for the team.", 'For Juma and family',
   ['Three African players have already gone from a trial to a contract at Palmeiras.', 'In August your coach asked you to play for the team first. He also spoke of your great talent and said you will grow if you do.', 'Arrive fit and rested, and agree the calendar with your club and the national team.'], "Release the ball a touch earlier near the box, starting with the trial in February."),
 'federation': ('WATCHLIST', "Two goals on the way to the final helped Tanzania's under-20s qualify for Ghana 2027.", 'For the federation',
   ['His semi-final goal came straight from a corner.', 'He started the semi-final and forced a fine save from a free-kick in the final.', 'He is young enough for the Under-20 Africa Cup of Nations in Ghana, from 14 March 2027.'], "Keep him central to the under-20 plan for Ghana, from 14 March 2027.")}
AUD = {k: AUD0[k] for k in ('agents', 'clubs', 'family', 'federation')}  # Andrew's reading order, 26 Dec 2026: scouts and agents first
tabs = ''.join(f'<label for="aud-{k}" class="tab" role="tab" data-aud="{k}">{t(n)}</label>' for k, n in [('agents',"Scouts & agents"),('clubs','Clubs'),('family','Player & family'),('federation','Federation')])
radios = ''.join(f'<input type="radio" name="aud" id="aud-{k}" class="aud-r"{" checked" if k=="agents" else ""}>' for k in AUD)
verd = ''.join(f'<div class="aud-panel" data-aud="{k}"><span class="verdict">{t(v[0])}</span><p class="pitchline">{t(v[1])}</p></div>' for k, v in AUD.items())
means = ''.join(f'<div class="aud-panel" data-aud="{k}"><h3>{t(v[2])}</h3><ul class="ticks">' + ''.join(f'<li>{t(x)}</li>' for x in v[3]) + f'</ul><p class="nextstep"><span>{t("Next step")}</span> {t(v[4])}</p></div>' for k, v in AUD.items())
kp = ''.join(f'<div class="kpi"><div class="kv">{a}</div><p>{t(c)}</p></div>' for a, c in [('5','confirmed goals since October 2025'),('1/5',"of Fountain Gate's 25 league goals came with his goal or assist (25 is Wikipedia's count)"),('0',"defeats in the five league matches where the official pages show his goal or assist"),('2','league awards for 2025/26')])
steps = ''.join(f'<li><em aria-hidden="true">{i+1}</em><b>{t(a)}</b><p>{t(b)}</p></li>' for i,(a,b) in enumerate([('Future Star academy, Arusha','His first football school.'),('Fountain Gate','A school scholarship for his football, then the first team.'),('Young Africans, July 2026','A three-year contract, after talks with Genk of Belgium did not advance.'),('Palmeiras, February 2027','A trial with the under-20s. He remains a Young Africans player.')]))
rows = [('21 October 2026','Young Africans 4–1 CFFA','Goal in the 82nd minute. His club became the first into the CAF Champions League group stage.'),
 ('24 September 2026','Tanzania 1–1 Sudan','Final of the CECAFA under-20 qualifiers, lost on penalties. His free-kick forced a fine save.'),
 ('22 September 2026','Tanzania 2–0 Burundi','Semi-final. He scored straight from a corner and Tanzania qualified for the Under-20 Africa Cup of Nations.'),
 ('15 September 2026','Tanzania 3–0 Rwanda',"Tanzania's second goal, in the first half."),
 ('2025/26 league season','Fountain Gate','Two goals and three assists on official match pages; Mwanaspoti reports four assists.')]
MATCH = {'Tanzania 1–1 Sudan':('Tanzanie 1–1 Soudan','Tanzânia 1–1 Sudão','Tanzania 1–1 Sudan'),'Tanzania 2–0 Burundi':('Tanzanie 2–0 Burundi','Tanzânia 2–0 Burundi','Tanzania 2–0 Burundi'),'Tanzania 3–0 Rwanda':('Tanzanie 3–0 Rwanda','Tanzânia 3–0 Ruanda','Tanzania 3–0 Rwanda'),'Young Africans 4–1 CFFA':('Young Africans 4–1 CFFA',)*3}
for k, v in MATCH.items(): EN[k] = (k, *v)
tbl = ''.join(f'<tr><td>{t(a)}</td><td><b>{t(b)}</b></td><td>{t(c)}</td></tr>' for a,b,c in rows)
def pizza(vals, cols):
    n=len(vals);cx=160;R=150;r0=30;rr=lambda v:r0+(R-r0)*(v-4)/4;o=f'<svg viewBox="0 0 320 320" class="pz" aria-hidden="true"><circle cx="160" cy="160" r="{R}" fill="#D5E0F0"/>'
    for i,v in enumerate(vals):
        a,b=2*math.pi*i/n+.02,2*math.pi*(i+1)/n-.02;r=rr(v) if v else R;p=lambda q,x:f'{cx+q*math.sin(x):.1f} {cx-q*math.cos(x):.1f}'
        o+=f'<path d="M{p(r0,a)}L{p(r,a)}A{r:.1f} {r:.1f} 0 0 1 {p(r,b)}L{p(r0,b)}Z" '+(f'fill="{cols[i]}"/>' if v else 'fill="none" stroke="#5B6B8C" stroke-width="1.5" stroke-dasharray="3 5"/>')
        m=(a+b)/2;q=(r0+r)/2+8;o+=f'<text x="{cx+q*math.sin(m):.1f}" y="{cx-q*math.cos(m)+7:.1f}" text-anchor="middle" font-size="20" font-weight="800" fill="{"#EEF1F7" if v else "#041448"}">{i+1}</text>'
    return o+f'<circle cx="160" cy="160" r="{rr(7):.1f}" fill="none" stroke="#006CD2" stroke-width="2.5" stroke-dasharray="7 6"/></svg>'
N,B='#041448','#0059AD'
A4=[('Technical',6.3),('Tactical',6.1),('Physical',6.2),('Mental',6.2)]
W=[('Acceleration',6.2,B),('One against one',6.4,N),('Carrying the ball',6.2,N),('Crossing and delivery',6.4,N),('Decisions near goal',5.8,B),('Creating chances',6.3,B),('Movement without the ball',None,B),('Finishing',6.3,N),('Defensive work',None,B),("Unpredictability",6.2,B)]
def G(v):
    n=f'{v:.1f}';c=n.replace('.',',');k=f'{n} out of 10';EN[k]=(k,f'{c} sur 10',f'{c} de 10',f'{n} kati ya 10');return k
leg=lambda L:'<ol class="pl">'+''.join(f'<li><div><span>{t(x[0])}</span> <b>{t(G(x[1]))}</b></div></li>' if x[1] else f'<li><div><span>{t(x[0])}</span> <i>{t("Next review")}</i></div></li>' for x in L)+'</ol>'
li=lambda xs:''.join(f'<li>{t(x)}</li>' for x in xs)
vids=' '.join(f'<a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener"{"" if n in EN else ' translate="no"'}>{t(n) if n in EN else n}</a>' for n,v in [('Tanzania–Burundi (Azam TV)','UwYkfAI-7_s'),('Tanzania–Rwanda (CECAFA)','lrHw3bdek38'),('Young Africans–CFFA (Azam TV)','y9zBX6L5Jwc'),('Player feature (Azam TV)','eQjQFk1uDYk')])
peer=''.join(f'<tr{c}><td>{n}</td><td><i></i></td><td><i></i></td></tr>' for c,n in [(' class="me"','<b translate="no">Juma Abushiri</b>'),('',t('Richard Okello, Uganda')),('',t('A Tanzania team-mate, winger'))])
SRC=[('Afritech Sports, 20.09.2026',''),('365Scores','https://www.365scores.com/pt-br/news/magazine/juma-abushiri-tanzania-palmeiras/'),('ge.globo','https://ge.globo.com/futebol/times/palmeiras/noticia/2026/12/23/palmeiras-trara-atacante-da-tanzania-para-periodo-de-testes-no-inicio-de-2027-saiba-detalhes.ghtml'),('Palmeiras','https://palmeiras.com.br/noticias/palmeiras-bate-corinthians-novamente-e-conquista-paulista-sub-20/'),('UOL','https://www.uol.com.br/esporte/futebol/ultimas-noticias/2026/12/23/palmeiras-acerta-com-atacante-da-tanzania-para-periodo-de-testes-conheca.ghtm'),('The Citizen, 24.12.2026','https://www.thecitizen.co.tz/tanzania/sports/football/brazilian-giants-palmeiras-target-abushiri-for-youth-assessment-11260278'),('The Citizen, 07.2026','https://www.thecitizen.co.tz/tanzania/sports/football/new-winger-abushiri-ready-for-the-challenge-at-yanga-11081692'),('CECAFA, 16.09.2026','https://cecafaonline.com/hosts-tanzania-burundi-roar-on-day-1-of-afcon-u-20-qualifiers/'),('Xtra 90, 09.2026','https://xtra90pages.com/story/7162/ngorongoro-heroes-make-strong-cecafa-u-20-start-with-3-0-win-over-rwanda/en/'),('Mwanaspoti','https://www.mwanaspoti.co.tz/ms/soka/safari-ya-chuga-boy-brazil-yaiva-11259110'),('Xtra 90','https://xtra90pages.com/yanga/story/23187/chuga-boy-sasa-kutimkia-brazil-mwishoni-mwa-mwezi-huu/en/'),('iDiski Times','https://www.idiskitimes.co.za/sa-stars-abroad/mngqithi-reprimands-young-yanga-midfielder/'),('CAF Champions League','https://www.cafonline.com/caf-champions-league/news/young-africans-sweep-past-cffa-to-become-the-first-to-reach-totalenergies-caf-champions-league-group-stage/'),('CAF U-20','https://www.cafonline.com/caf-u-20-africa-cup-of-nations/news/sudan-defeat-tanzania-on-penalties-to-claim-historic-cecafa-u-20-title/'),('CECAFA','https://cecafaonline.com/tanzania-book-caf-u-20-africa-cup-of-nations-ticket/'),('Kawowo Sports','https://kawowo.com/2026/09/22/tanzania-edge-burundi-to-progress-for-afcon-u-20/'),('Wikipedia, CECAFA U-20 2026','https://en.wikipedia.org/wiki/2026_CECAFA_U-20_Championship'),('Wikipedia, U-20 AFCON 2027','https://en.wikipedia.org/wiki/2027_U-20_Africa_Cup_of_Nations'),('Wikipedia, Ligi Kuu 2025–26','https://en.wikipedia.org/wiki/2025%E2%80%9326_Tanzanian_Premier_League'),('Diramakini','https://www.diramakini.co.tz/2025/11/issa-abushiri-wa-fountain-gate-fc-ndiye.html'),('Daily News','https://dailynews.co.tz/feisal-chama-win-big-at-tff-awards/'),('FIFA RSTP 2027','https://fas.org.sg/wp-content/uploads/2026/09/FIFA-RSTP_January-2027_EN.pdf')]+[(f'Ligi Kuu {n}',f'https://ligikuu.co.tz/event/{e}') for n,e in [('22.10.2025',13442),('10.05.2026',16555),('21.05.2026',16568),('24.05.2026',16573),('30.06.2026',16616)]]
src=''.join((f'<li><a href="{u}" rel="noopener">{n}</a></li>' if u else f'<li>{n}</li>') for n,u in SRC)
URL='https://afritech-advisory.github.io/afritech-sports-cv-desk/juma-abushiri/'
CTA=f'<a class="btn" href="{WA}"{WAL} target="_blank" rel="noopener">{t("Message us for our East Africa watchlist")}</a>'
OG="Tanzanian winger, 18, league Best Young Player 2025/26, due for a trial with Palmeiras under-20s in early 2027."
out=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="robots" content="noai, noimageai"><meta name="copyright" content="© 2026 Afritech Sports Technology and Innovation Group Limited">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Juma Issa Abushiri Scouting Dashboard</title>
<meta name="description" content="{OG}">
<meta property="og:type" content="profile">
<meta property="og:title" content="Juma Issa Abushiri | Player CV | Afritech Sports">
<meta property="og:description" content="{OG}">
<meta property="og:url" content="{URL}">
<link rel="canonical" href="{URL}">
{page_css}
<meta property="og:image" content="{URL}share.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<style>.peer{{width:100%;border-collapse:collapse;margin:8px 0}}.cols+h3{{margin-top:30px}}.peer th,.peer td{{padding:10px 8px;text-align:center;border-top:1px solid var(--line)}}.peer th:first-child,.peer td:first-child{{text-align:left}}.peer i{{display:inline-block;width:18px;height:18px;border-radius:50%;background:#0059AD}}.peer .me{{background:var(--teal-soft)}}.vids a{{display:inline-block;padding:8px 0}}.initials{{display:grid;place-items:center;width:150px;height:150px;border-radius:50%;border:5px solid var(--teal);background:#041448;color:#EEF1F7;font:800 48px/1 Montserrat,sans-serif}}
.id>div{{min-width:0}}h1{{font-size:clamp(34px,4.1vw,46px)}}a.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:52px;text-decoration:none;margin-top:16px}}
.kpis{{grid-template-columns:repeat(4,1fr)}}.nextstep .L{{display:inline;padding:0;margin:0;background:none;font:inherit;letter-spacing:normal;text-transform:none}}.nextstep>span:not(.L) .L{{text-transform:uppercase;letter-spacing:.08em}}
.steps{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}.steps li{{background:var(--teal-soft);border-radius:18px;padding:16px;min-width:0}}.steps em{{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#0059AD;color:#EEF1F7;font-style:normal;font-weight:800;margin-bottom:8px}}.steps p{{margin:4px 0 0}}.steps li:last-child{{background:#041448;color:#EEF1F7}}.steps li:last-child em{{background:#7DB8F2;color:#041448}}
.rec td{{padding:12px 8px;vertical-align:top;border:0}}.rec tr{{border-top:1px solid var(--line)}}.rec td:nth-child(-n+2){{white-space:nowrap}}.rec{{width:100%;border-collapse:collapse}}
.cols{{display:grid;gap:18px}}.pz{{display:block;width:100%;max-width:320px;margin:8px auto}}.pl{{padding-left:26px;margin:10px 0 0}}.pl li{{padding:5px 0;border-bottom:1px solid var(--line)}}.pl li>div{{display:flex;justify-content:space-between;gap:12px}}.pl b{{color:var(--teal)}}.pl i{{font-style:normal;color:var(--muted);text-align:right}}
.vids{{margin-top:4px;display:flex;flex-wrap:wrap;gap:0 24px}}.pl b,.pl i{{white-space:nowrap;flex:none}}.rec+h3{{margin-top:30px}}.cols>.card{{align-self:start}}.srcs{{columns:2;padding-left:20px}}.srcs a{{display:inline-block;padding:6px 0}}.last{{background:#041448!important;color:#EEF1F7}}.last h2,.last .lead{{color:#EEF1F7}}.last .contact{{color:#7DB8F2;font-weight:700;overflow-wrap:anywhere}}.last .contact a{{color:#7DB8F2;display:inline-block;padding:8px 0}}.afs-langs{{margin:18px 0}}
@media(min-width:860px){{.cols{{grid-template-columns:1fr 1fr}}}}@media(max-width:860px){{.steps,.kpis{{grid-template-columns:1fr 1fr}}.kpis .kpi{{grid-column:auto!important}}}}
@media(max-width:640px){{.top .tabs{{flex-wrap:wrap;overflow:visible}}.top{{position:static}}.initials{{width:104px;height:104px;font-size:36px}}.steps{{grid-template-columns:1fr}}.srcs{{columns:1}}.rec tr{{display:block;padding:12px 0}}.rec td{{display:block;padding:2px 0;white-space:normal!important}}a.btn{{width:100%}}}}</style>
</head>
<body>
{radios}
<div class="page">
<header class="top"><div class="wrap">
  <div class="brand"><img src="{logo}" alt="Afritech Sports Technology and Innovation Group"><div><b>JUMA ISSA ABUSHIRI</b><span>{t("Scouting dashboard · 26 December 2026")}</span></div></div>
  <nav class="tabs" role="tablist" aria-label="View this page as">{tabs}</nav>
</div></header>
<main class="wrap">
<!-- afs-langs:start --><!-- afs-langs:end -->
<section class="hero sec-hero" id="top">
  <div class="hero-grid">
    <div class="card"><div class="id"><div class="initials" aria-hidden="true">JA</div>
        <div><p class="eyebrow">{t("Player CV")}</p><h1>Juma Issa Abushiri</h1><p class="sub">{t("Left-footed winger · Young Africans · Tanzania under-20 · aged 18")}</p><p class="sub"><b>{t("Plays on either wing. Our view: best on the right, coming inside onto his left foot")}</b></p></div></div>
      {verd}
      <p>{t("Our report of 20 September 2026 named him among Tanzania's scorers and wingers at the under-20 qualifiers.")}</p>
      {CTA}
    </div>
    <div class="card means" style="display:block;margin-top:0">{means}<p>{t("We review him again at the Under-20 Africa Cup of Nations and update his grade by 26 March 2027.")}</p></div>
  </div>
  <div class="kpis">{kp}</div>
  <ul class="jump" aria-label="Jump to section"><li><a href="#route">{t("His route")}</a></li><li><a href="#record">{t("His record")}</a></li><li><a href="#game">{t("His game")}</a></li><li><a href="#trial">{t("Trial")}</a></li><li><a href="#sources">{t("Sources")}</a></li></ul>
</section>
<section id="route" class="sec"><p class="eyebrow">{t("His route")}</p><h2>{t("From Fountain Gate to a trial at Palmeiras")}</h2><p class="lead">{t('A school football scholarship, league minutes at 17, then a Palmeiras scout who saw him on video.')}</p><ol class="steps">{steps}</ol><p>{t("Also written Djuma Abushiri and Juma Aushiri; known at home as Chuga Boy.")}</p><p>{t("For East African academies: Palmeiras' scout first saw him on video. Film your full matches, name your players and keep the files ready to share.")}</p></section>
<section id="record" class="sec"><p class="eyebrow">{t("His record")}</p><h2>{t("Goals for club and country")}</h2><p class="lead">{t("Newest first. Only matches where an official record or a match report confirms his part.")}</p><table class="rec"><tbody>{tbl}</tbody></table><h3>{t("Official video")}</h3><p class="vids">{vids}</p></section>
<section id="game" class="sec"><p class="eyebrow">{t("His game")}</p><h2>{t("Dribbling and delivery lead the way")}</h2>
<p class="how">{t("How to read: a longer slice is a higher grade out of 10, from 4 at the centre to 8 at the edge. The dashed ring is 7. Match each number to the list.")}</p>
<div class="cols"><div class="card"><h3>{t('Technique leads the four areas')}</h3>{pizza([x[1] for x in A4],[N,B,N,B])}{leg(A4)}</div><div class="card"><h3>{t('One against one and delivery lead')}</h3>{pizza([x[1] for x in W],[x[2] for x in W])}{leg(W)}</div></div>
<h3>{t("Three wingers, and the only three players to score in both rounds")}</h3><p class="how">{t("How to read: each dot is one goal at the 2026 CECAFA under-20 qualifiers. Same position: the three scoring wingers named in our September report. Goals counted from Wikipedia's list.")}</p><table class="peer"><thead><tr><th></th><th>{t("Group")}</th><th>{t("Semi-final")}</th></tr></thead><tbody>{peer}</tbody></table><p class="how">{t("Benchmark radar not produced due to insufficient verified comparative data.")}</p>
<p class="how">{t("Early signal: graded by Afritech Sports on 26 December 2026 against African under-20 and league players, from official records, press reports and our September report. Full matches are the next review.")}</p></section>
<section id="fit" class="sec"><p class="eyebrow">{t("Where he fits")}</p><h2>{t("A right winger in a front three")}</h2><ul class="ticks">{li(["At Palmeiras: the club's analysis praises his speed, dribbling and finishing, and its under-20s scored 50 goals in 24 games to win the 2026 São Paulo state title.","Teams that attack space quickly and want width on both sides.","Coaches who give a young winger freedom wide and clear rules near the box.","Sides that value set pieces: he scored from a corner and tested the goalkeeper from a free-kick."])}</ul></section>
<section id="trial" class="sec"><p class="eyebrow">{t("The trial at Palmeiras")}</p><h2>{t("What has been agreed")}</h2><ul class="ticks">{li(['He is expected in early February 2027, according to ge.globo and UOL. Xtra 90 alone reports his club saying the end of December.',"His visa has been issued.","He is due to play for the under-20s in an unofficial competition.","If the trial goes well, Palmeiras would buy a percentage of his rights, with an option on more.","Separately, FIFA's rules allow a trial of up to eight weeks per season with one club for players aged 21 and under. No length has been announced for this one."])}</ul></section>
<section id="sources" class="sec"><p class="eyebrow">{t("Sources")}</p><h2>{t("Where the facts come from")}</h2><p>{t("Opened on 26 December 2026.")}</p><ul class="srcs" translate="no">{src}</ul></section>
<section id="contact" class="sec last"><h2>{t("Who else should you be watching in East Africa?")}</h2><p class="lead">{t("Tell us the position and age group you need, and we will send you our East Africa watchlist.")}</p>{CTA}<p class="contact" translate="no"><a href="mailto:andrewrukidi@gmail.com">andrewrukidi@gmail.com</a> · <a href="https://wa.me/254723859787">+254 723 859 787</a></p><p>{t("Produced by Afritech Sports Technology and Innovation Group Limited.")}</p></section>
</main></div>
</body></html>
'''
# share picture: share.png, 1200x630, kept in the folder
(ROOT/'juma-abushiri').mkdir(exist_ok=True)
(ROOT/'juma-abushiri/index.html').write_text(out,encoding='utf-8')
for i,c in enumerate(('fr','pt','sw'),1):
    f=ROOT/'i18n'/f'{c}.json';raw=f.read_text(encoding='utf-8');d=json.loads(raw);new=[k for k in EN if k not in d]
    for k in new: d[k]=EN[k][i].replace("'",'’') if c=='fr' else EN[k][i]
    if new: f.write_text(json.dumps(d,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print(c,len(new),'added; kept existing:',[(k,d[k]) for k in EN if d[k]!=EN[k][i]])
