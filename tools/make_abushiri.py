# Builds juma-abushiri/index.html (26 Dec 2026) from the scouting report of the same date. English source; French, Brazilian
# Portuguese and Kiswahili are in T below and go into i18n/*.json. Run before tools/build.py.
# No date of birth, photo, fee or representative on the page. No player under 18 is named.
import re, html, json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
j = (ROOT / 'jackson-dwanga/index.html').read_text(encoding='utf-8')
page_css = re.search(r'<head>.*?(<style[^>]*>.*?</style>)', j, re.S).group(1)
logo = re.search(r'<div class="brand">\s*<img src="([^"]+)"', j).group(1)
WA = 'https://wa.me/254723859787?text=Hello%20Afritech%20Sports%2C%20please%20send%20me%20your%20East%20Africa%20watchlist.'
T = [tuple(x.split(' | ')) for x in '''Scouting dashboard · 26 December 2026 | Tableau de scouting · 26 décembre 2026 | Painel de scouting · 26 de dezembro de 2026 | Dashibodi ya uskauti · 26 Desemba 2026
Player CV | CV du joueur | CV do jogador | CV ya mchezaji
Left-footed winger · Young Africans · Tanzania under-20 · aged 18 | Ailier gaucher · Young Africans · Tanzanie U20 · 18 ans | Ponta canhoto · Young Africans · Seleção sub-20 da Tanzânia · 18 anos | Winga wa mguu wa kushoto · Young Africans · Tanzania U20 · miaka 18
Best on the right, coming inside onto his left foot | Meilleur à droite, quand il rentre sur son pied gauche | Rende mais pela direita, cortando para a perna esquerda | Hung'ara zaidi upande wa kulia, akiingia ndani kwa mguu wa kushoto
A left-footer who takes on full-backs and scores in semi-finals. Palmeiras of Brazil have agreed a trial with his club for early 2027. | Un gaucher qui défie les latéraux et marque en demi-finale. Palmeiras, au Brésil, a convenu avec son club d'une période d'essai début 2027. | Um canhoto que encara os laterais e faz gols em semifinais. O Palmeiras acertou com o clube dele um período de testes no início de 2027. | Mchezaji wa mguu wa kushoto anayewakabili mabeki wa pembeni na kufunga katika nusu fainali. Palmeiras ya Brazil imekubaliana na klabu yake kumpa majaribio mwanzoni mwa 2027.
An 18-year-old with two league awards, a Champions League goal and a clear next step: regular senior minutes. | Un joueur de 18 ans avec deux distinctions en championnat, un but en Ligue des champions et une prochaine étape claire : jouer régulièrement chez les seniors. | Um jogador de 18 anos com dois prêmios na liga, um gol na Liga dos Campeões e um próximo passo claro: jogar com regularidade no profissional. | Mchezaji wa miaka 18 mwenye tuzo mbili za ligi, bao la Ligi ya Mabingwa na hatua inayofuata iliyo wazi: kucheza mara kwa mara katika timu ya wakubwa.
Your goals and awards have brought a scout from Brazil to your door. The trial is the moment to show how well you play for the team. | Tes buts et tes distinctions ont attiré un recruteur du Brésil. L'essai est le moment de montrer à quel point tu joues pour l'équipe. | Seus gols e prêmios chamaram a atenção de um olheiro do Brasil. O período de testes é a hora de mostrar como você joga para a equipe. | Mabao na tuzo zako zimemvutia skauti kutoka Brazil. Majaribio ni wakati wa kuonyesha jinsi unavyoichezea timu.
Two goals on the way to the final kept Tanzania's under-20s on course for Ghana 2027. | Deux buts sur la route de la finale ont aidé les U20 de Tanzanie à se qualifier pour le Ghana 2027. | Dois gols no caminho até a final ajudaram a seleção sub-20 da Tanzânia a chegar a Gana 2027. | Mabao mawili kuelekea fainali yaliisaidia Tanzania U20 kufuzu kwenda Ghana 2027.
For clubs | Pour les clubs | Para clubes | Kwa klabu
For agents | Pour les agents | Para agentes | Kwa mawakala
For Juma and family | Pour Juma et sa famille | Para Juma e família | Kwa Juma na familia
For the federation | Pour la fédération | Para a federação | Kwa shirikisho
He was one of only three players to score in both the group stage and a semi-final at the 2026 CECAFA under-20 qualifiers. | Il est l'un des trois seuls joueurs à avoir marqué en phase de groupes et en demi-finale des éliminatoires U20 de la CECAFA 2026. | Foi um dos únicos três jogadores a marcar na fase de grupos e na semifinal das eliminatórias sub-20 da CECAFA de 2026. | Alikuwa mmoja wa wachezaji watatu pekee waliofunga katika hatua ya makundi na nusu fainali za kufuzu za CECAFA U20 2026.
His semi-final goal came straight from a corner. | Son but en demi-finale est venu directement d'un corner. | O gol da semifinal saiu direto de um escanteio. | Bao lake la nusu fainali lilitokana na kona iliyoingia moja kwa moja.
Best suited to under-20 teams of professional clubs and first-team squads in established African top flights. | Profil adapté aux équipes U20 de clubs professionnels et aux effectifs de bonnes premières divisions africaines. | Perfil indicado para equipes sub-20 de clubes profissionais e elencos de ligas africanas consolidadas. | Anafaa zaidi timu za U20 za klabu za kulipwa na vikosi vya kwanza vya ligi kuu imara za Afrika.
League Player of the Month for October 2025 and Best Young Player for 2025/26. | Joueur du mois du championnat en octobre 2025 et meilleur jeune 2025/26. | Jogador do mês da liga em outubro de 2025 e melhor jovem de 2025/26. | Mchezaji bora wa mwezi Oktoba 2025 na mchezaji bora chipukizi wa msimu 2025/26.
Three-year contract with Young Africans from July 2026. | Contrat de trois ans avec Young Africans depuis juillet 2026. | Contrato de três anos com o Young Africans desde julho de 2026. | Mkataba wa miaka mitatu na Young Africans tangu Julai 2026.
If the trial goes well, Palmeiras would buy a percentage of his rights, with an option on more. | Si l'essai est concluant, Palmeiras achèterait un pourcentage de ses droits, avec une option sur une part plus grande. | Se for aprovado, o Palmeiras comprará um percentual dos direitos, com opção de ampliar essa fatia. | Akifaulu majaribio, Palmeiras itanunua asilimia ya haki zake, ikiwa na nafasi ya kuongeza sehemu hiyo.
Three African players have already gone from a trial to a contract at Palmeiras. | Trois joueurs africains sont déjà passés de l'essai au contrat à Palmeiras. | Três jogadores africanos já passaram do teste ao contrato no Palmeiras. | Wachezaji watatu wa Afrika tayari wametoka majaribio hadi mkataba Palmeiras.
His coach in August asked for one thing: play for the team, and he will grow. | En août, son entraîneur lui a demandé une chose : jouer pour l'équipe, et il progressera. | Em agosto, o técnico pediu uma coisa: jogar para a equipe, e ele vai crescer. | Mwezi Agosti kocha wake aliomba jambo moja: aichezee timu, naye atakua.
Arrive fit and rested, and agree the calendar with your club and the national team. | Arrive en forme et reposé, et fixe le calendrier avec ton club et la sélection. | Chegue em forma e descansado, e combine o calendário com o clube e a seleção. | Fika ukiwa fiti na umepumzika, na kubaliana ratiba na klabu yako na timu ya taifa.
He started the semi-final and forced a fine save from a free-kick in the final. | Il a débuté la demi-finale et obligé le gardien à un bel arrêt sur coup franc en finale. | Foi titular na semifinal e, na final, obrigou o goleiro a fazer grande defesa em cobrança de falta. | Alianza nusu fainali na kumlazimisha kipa kuokoa vizuri mpira wa adhabu katika fainali.
He is young enough for the Under-20 Africa Cup of Nations in Ghana, from 14 March 2027. | Il a l'âge requis pour la CAN U20 au Ghana, à partir du 14 mars 2027. | Tem idade para a Copa Africana sub-20 em Gana, a partir de 14 de março de 2027. | Umri wake unamruhusu kucheza AFCON U20 nchini Ghana, kuanzia 14 Machi 2027.
Follow the trial and his next ten club matches. | Suivre l'essai et ses dix prochains matchs en club. | Acompanhar os testes e os próximos dez jogos pelo clube. | Fuatilia majaribio na mechi zake kumi zijazo za klabu.
Settle his calendar for early 2027, then build his minutes. | Fixer son calendrier de début 2027, puis augmenter son temps de jeu. | Definir o calendário do início de 2027 e depois somar minutos. | Panga ratiba yake ya mwanzo wa 2027, kisha ongeza dakika za kucheza.
Release the ball a touch earlier near the box. | Lâcher le ballon un peu plus tôt près de la surface. | Soltar a bola um pouco antes perto da área. | Achia mpira mapema kidogo karibu na boksi.
Keep him central to the under-20 plan for Ghana. | Le garder au cœur du projet U20 pour le Ghana. | Mantê-lo como peça central do sub-20 para Gana. | Mbakishe kuwa nguzo ya mpango wa U20 kwa Ghana.
confirmed goals since October 2025 | buts confirmés depuis octobre 2025 | gols confirmados desde outubro de 2025 | mabao yaliyothibitishwa tangu Oktoba 2025
of Fountain Gate's 25 league goals came with his goal or assist | des 25 buts de Fountain Gate en championnat avec son but ou sa passe | dos 25 gols do Fountain Gate na liga com gol ou assistência dele | ya mabao 25 ya ligi ya Fountain Gate yalitokana na bao au pasi yake
defeats in the league matches where he scored or assisted | défaite dans les matchs de championnat où il a marqué ou fait une passe décisive | derrotas nos jogos da liga em que fez gol ou deu assistência | vichapo katika mechi za ligi alizofunga au kutoa pasi ya bao
league awards for 2025/26 | distinctions en championnat 2025/26 | prêmios da liga em 2025/26 | tuzo za ligi msimu wa 2025/26
Ask for our East Africa watchlist | Demandez notre liste de talents d'Afrique de l'Est | Peça nossa lista de talentos da África Oriental | Omba orodha yetu ya vipaji vya Afrika Mashariki
His route | Son parcours | Trajetória | Safari yake
His record | Ses matchs | Números | Rekodi yake
Trial | Essai | Testes | Majaribio
Sources | Sources | Fontes | Vyanzo
From Fountain Gate to a trial at Palmeiras | De Fountain Gate à un essai à Palmeiras | Do Fountain Gate aos testes no Palmeiras | Kutoka Fountain Gate hadi majaribio Palmeiras
A school football scholarship, then league minutes at 17, then a scout's screen in West Africa. | Une bourse de football à l'école, du temps de jeu en championnat à 17 ans, puis l'écran d'un recruteur en Afrique de l'Ouest. | Uma bolsa escolar de futebol, minutos na liga aos 17 anos e, depois, a tela de um olheiro na África Ocidental. | Ufadhili wa shule kwa ajili ya soka, dakika za ligi akiwa na miaka 17, kisha skrini ya skauti Afrika Magharibi.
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
Final of the CECAFA under-20 qualifiers, lost on penalties. His free-kick forced a fine save. | Finale des éliminatoires U20 de la CECAFA, perdue aux tirs au but. Son coup franc a obligé le gardien à un bel arrêt. | Final das eliminatórias sub-20 da CECAFA, perdida nos pênaltis. A falta cobrada por ele exigiu grande defesa. | Fainali ya kufuzu ya CECAFA U20, walipoteza kwa penalti. Mpira wake wa adhabu uliokolewa vizuri na kipa.
22 September 2026 | 22 septembre 2026 | 22 de setembro de 2026 | 22 Septemba 2026
Semi-final. He scored straight from a corner and Tanzania qualified for the Under-20 Africa Cup of Nations. | Demi-finale. Il a marqué directement sur corner et la Tanzanie s'est qualifiée pour la CAN U20. | Semifinal. Fez um gol olímpico e a Tanzânia se classificou para a Copa Africana sub-20. | Nusu fainali. Alifunga moja kwa moja kutoka kona na Tanzania ikafuzu AFCON U20.
15 September 2026 | 15 septembre 2026 | 15 de setembro de 2026 | 15 Septemba 2026
Tanzania's second goal, in the first half. | Deuxième but de la Tanzanie, en première période. | Segundo gol da Tanzânia, no primeiro tempo. | Bao la pili la Tanzania, kipindi cha kwanza.
2025/26 league season | Championnat 2025/26 | Temporada 2025/26 da liga | Msimu wa ligi 2025/26
Two goals and three assists on official match pages; Mwanaspoti reports four assists. | Deux buts et trois passes décisives sur les feuilles officielles ; Mwanaspoti en annonce quatre. | Dois gols e três assistências nas páginas oficiais dos jogos; o Mwanaspoti registra quatro assistências. | Mabao mawili na pasi tatu za mabao kwenye kurasa rasmi za mechi; Mwanaspoti linaripoti pasi nne.
His game | Son jeu | O jogo dele | Mchezo wake
Dribbling and delivery lead the way | Le dribble et la qualité de centre en tête | Drible e bola na área são os destaques | Chenga na pasi za hatari ndizo nguzo zake
How to read: a longer slice is a higher grade out of 10, from 4 at the centre to 8 at the edge. The dashed ring is 7. Match each number to the list. | Lecture : plus la part est longue, plus la note sur 10 est élevée, de 4 au centre à 8 au bord. Le cercle en pointillés est à 7. Chaque numéro renvoie à la liste. | Como ler: quanto maior a fatia, maior a nota de 0 a 10, de 4 no centro a 8 na borda. O círculo tracejado marca 7. Cada número corresponde à lista. | Jinsi ya kusoma: kipande kirefu kina alama ya juu kati ya 10, kuanzia 4 katikati hadi 8 pembeni. Duara la nukta ni 7. Linganisha kila namba na orodha.
Early signal: graded on 26 December 2026 from official records, press reports and our September report. Full matches are the next review. | Premier signal : notes du 26 décembre 2026, d'après les documents officiels, la presse et notre rapport de septembre. Les matchs complets seront l'étape suivante. | Sinal inicial: notas de 26 de dezembro de 2026, com base em registros oficiais, imprensa e nosso relatório de setembro. A próxima revisão usará jogos completos. | Ishara ya awali: alama za 26 Desemba 2026 kutoka rekodi rasmi, ripoti za habari na ripoti yetu ya Septemba. Mechi kamili ndizo tathmini inayofuata.
Four areas | Quatre domaines | Quatro áreas | Maeneo manne
Ten qualities of a winger | Dix qualités d'un ailier | Dez qualidades de um ponta | Sifa kumi za winga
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
Surprise | Imprévisibilité | Imprevisibilidade | Kushtukiza
Next review | Prochaine évaluation | Próxima revisão | Tathmini ijayo
Where he fits | Où il s'intègre | Onde ele se encaixa | Anapofaa
A right winger in a front three | Ailier droit dans une attaque à trois | Ponta-direita em um ataque com três | Winga wa kulia katika safu ya washambuliaji watatu
Teams that attack space quickly and want width on both sides. | Les équipes qui attaquent vite les espaces et veulent de la largeur des deux côtés. | Equipes que atacam o espaço com velocidade e querem amplitude dos dois lados. | Timu zinazoshambulia nafasi kwa haraka na zinazotaka upana pande zote mbili.
Coaches who give a young winger freedom wide and clear rules near the box. | Les entraîneurs qui laissent un jeune ailier libre sur le côté, avec des consignes claires près de la surface. | Técnicos que dão liberdade ao jovem ponta pelos lados e regras claras perto da área. | Makocha wanaompa winga kijana uhuru pembeni na kanuni wazi karibu na boksi.
Sides that value set pieces: he scored from a corner and tested the goalkeeper from a free-kick. | Les équipes qui valorisent les coups de pied arrêtés : il a marqué sur corner et inquiété le gardien sur coup franc. | Times que valorizam a bola parada: marcou de escanteio e exigiu o goleiro em cobrança de falta. | Timu zinazothamini mipira iliyokufa: alifunga kwa kona na kumjaribu kipa kwa mpira wa adhabu.
The trial at Palmeiras | L'essai à Palmeiras | Os testes no Palmeiras | Majaribio Palmeiras
What has been agreed | Ce qui est convenu | O que está acertado | Kilichokubaliwa
He is expected in early February 2027, according to ge.globo and UOL. His club had spoken of the end of December. | Il est attendu début février 2027, selon ge.globo et UOL. Son club avait évoqué la fin décembre. | Ele é esperado no início de fevereiro de 2027, segundo ge.globo e UOL. O clube dele havia falado em fim de dezembro. | Anatarajiwa mwanzoni mwa Februari 2027, kwa mujibu wa ge.globo na UOL. Klabu yake ilikuwa imetaja mwisho wa Desemba.
His visa has been issued. | Son visa a été délivré. | O visto já foi emitido. | Viza yake imetolewa.
He is due to play for the under-20s in an unofficial competition. | Il doit jouer avec les U20 dans une compétition non officielle. | Ele deve disputar uma competição não oficial com o sub-20. | Anatarajiwa kucheza na U20 katika mashindano yasiyo rasmi.
FIFA allows a trial of up to eight weeks per season for players aged 21 and under. | La FIFA autorise un essai de huit semaines maximum par saison pour les joueurs de 21 ans et moins. | A FIFA permite testes de até oito semanas por temporada para jogadores de até 21 anos. | FIFA inaruhusu majaribio ya hadi wiki nane kwa msimu kwa wachezaji wa miaka 21 na chini.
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
Agents | Agents | Agentes | Mawakala
Player & family | Joueur et famille | Jogador e família | Mchezaji na familia
Federation | Fédération | Federação | Shirikisho
Next step | Prochaine étape | Próximo passo | Hatua inayofuata'''.split('\n')]
EN = {}
for r in T:
    assert len(r) == 4, r
    EN[r[0]] = r
def t(s):
    assert s in EN, s
    return html.escape(s, quote=False)
AUD = {
 'clubs': ('MONITOR', 'A left-footer who takes on full-backs and scores in semi-finals. Palmeiras of Brazil have agreed a trial with his club for early 2027.', 'For clubs',
   ['He was one of only three players to score in both the group stage and a semi-final at the 2026 CECAFA under-20 qualifiers.', 'His semi-final goal came straight from a corner.', 'Best suited to under-20 teams of professional clubs and first-team squads in established African top flights.'], 'Follow the trial and his next ten club matches.'),
 'agents': ('DEVELOP FIRST', 'An 18-year-old with two league awards, a Champions League goal and a clear next step: regular senior minutes.', 'For agents',
   ['League Player of the Month for October 2025 and Best Young Player for 2025/26.', 'Three-year contract with Young Africans from July 2026.', 'If the trial goes well, Palmeiras would buy a percentage of his rights, with an option on more.'], 'Settle his calendar for early 2027, then build his minutes.'),
 'family': ('READY TO BE SEEN', 'Your goals and awards have brought a scout from Brazil to your door. The trial is the moment to show how well you play for the team.', 'For Juma and family',
   ['Three African players have already gone from a trial to a contract at Palmeiras.', 'His coach in August asked for one thing: play for the team, and he will grow.', 'Arrive fit and rested, and agree the calendar with your club and the national team.'], 'Release the ball a touch earlier near the box.'),
 'federation': ('WATCHLIST', "Two goals on the way to the final kept Tanzania's under-20s on course for Ghana 2027.", 'For the federation',
   ['His semi-final goal came straight from a corner.', 'He started the semi-final and forced a fine save from a free-kick in the final.', 'He is young enough for the Under-20 Africa Cup of Nations in Ghana, from 14 March 2027.'], 'Keep him central to the under-20 plan for Ghana.')}
tabs = ''.join(f'<label for="aud-{k}" class="tab" role="tab" data-aud="{k}">{t(n)}</label>' for k, n in [('clubs','Clubs'),('agents','Agents'),('family','Player & family'),('federation','Federation')])
radios = ''.join(f'<input type="radio" name="aud" id="aud-{k}" class="aud-r"{" checked" if k=="clubs" else ""}>' for k in AUD)
verd = ''.join(f'<div class="aud-panel" data-aud="{k}"><span class="verdict">{t(v[0])}</span><p class="pitchline">{t(v[1])}</p></div>' for k, v in AUD.items())
means = ''.join(f'<div class="aud-panel" data-aud="{k}"><h3>{t(v[2])}</h3><ul class="ticks">' + ''.join(f'<li>{t(x)}</li>' for x in v[3]) + f'</ul><p class="nextstep"><span>{t("Next step")}</span> {t(v[4])}</p></div>' for k, v in AUD.items())
kp = ''.join(f'<div class="kpi"><div class="kv">{a}</div><p>{t(c)}</p></div>' for a, c in [('5','confirmed goals since October 2025'),('1/5',"of Fountain Gate's 25 league goals came with his goal or assist"),('0','defeats in the league matches where he scored or assisted'),('2','league awards for 2025/26')])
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
W=[('Acceleration',6.2,B),('One against one',6.4,N),('Carrying the ball',6.2,N),('Crossing and delivery',6.4,N),('Decisions near goal',5.8,B),('Creating chances',6.3,B),('Movement without the ball',None,B),('Finishing',6.3,N),('Defensive work',None,B),('Surprise',6.2,B)]
leg=lambda L:'<ol class="pl">'+''.join(f'<li><div><span>{t(x[0])}</span> <b>{x[1]:.1f}</b></div></li>' if x[1] else f'<li><div><span>{t(x[0])}</span> <i>{t("Next review")}</i></div></li>' for x in L)+'</ol>'
li=lambda xs:''.join(f'<li>{t(x)}</li>' for x in xs)
SRC=[('ge.globo','https://ge.globo.com/futebol/times/palmeiras/noticia/2026/12/23/palmeiras-trara-atacante-da-tanzania-para-periodo-de-testes-no-inicio-de-2027-saiba-detalhes.ghtml'),('UOL','https://www.uol.com.br/esporte/futebol/ultimas-noticias/2026/12/23/palmeiras-acerta-com-atacante-da-tanzania-para-periodo-de-testes-conheca.ghtm'),('The Citizen, 24.12.2026','https://www.thecitizen.co.tz/tanzania/sports/football/brazilian-giants-palmeiras-target-abushiri-for-youth-assessment-11260278'),('The Citizen, 07.2026','https://www.thecitizen.co.tz/tanzania/sports/football/new-winger-abushiri-ready-for-the-challenge-at-yanga-11081692'),('Mwanaspoti','https://www.mwanaspoti.co.tz/ms/soka/safari-ya-chuga-boy-brazil-yaiva-11259110'),('Xtra 90','https://xtra90pages.com/yanga/story/23187/chuga-boy-sasa-kutimkia-brazil-mwishoni-mwa-mwezi-huu/en/'),('iDiski Times','https://www.idiskitimes.co.za/sa-stars-abroad/mngqithi-reprimands-young-yanga-midfielder/'),('CAF Champions League','https://www.cafonline.com/caf-champions-league/news/young-africans-sweep-past-cffa-to-become-the-first-to-reach-totalenergies-caf-champions-league-group-stage/'),('CAF U-20','https://www.cafonline.com/caf-u-20-africa-cup-of-nations/news/sudan-defeat-tanzania-on-penalties-to-claim-historic-cecafa-u-20-title/'),('CECAFA','https://cecafaonline.com/tanzania-book-caf-u-20-africa-cup-of-nations-ticket/'),('Kawowo Sports','https://kawowo.com/2026/09/22/tanzania-edge-burundi-to-progress-for-afcon-u-20/'),('Wikipedia, CECAFA U-20 2026','https://en.wikipedia.org/wiki/2026_CECAFA_U-20_Championship'),('Wikipedia, U-20 AFCON 2027','https://en.wikipedia.org/wiki/2027_U-20_Africa_Cup_of_Nations'),('Wikipedia, Ligi Kuu 2025–26','https://en.wikipedia.org/wiki/2025%E2%80%9326_Tanzanian_Premier_League'),('Diramakini','https://www.diramakini.co.tz/2025/11/issa-abushiri-wa-fountain-gate-fc-ndiye.html'),('Daily News','https://dailynews.co.tz/feisal-chama-win-big-at-tff-awards/'),('FIFA RSTP 2027','https://fas.org.sg/wp-content/uploads/2026/09/FIFA-RSTP_January-2027_EN.pdf')]+[(f'Ligi Kuu {n}',f'https://ligikuu.co.tz/event/{e}') for n,e in [('22.10.2025',13442),('10.05.2026',16555),('21.05.2026',16568),('24.05.2026',16573),('30.06.2026',16616)]]
src=''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n,u in SRC)
URL='https://afritech-advisory.github.io/afritech-sports-cv-desk/juma-abushiri/'
CTA=f'<a class="btn" href="{WA}" target="_blank" rel="noopener">{t("Ask for our East Africa watchlist")}</a>'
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
<style>.initials{{display:grid;place-items:center;width:150px;height:150px;border-radius:50%;border:5px solid var(--teal);background:#041448;color:#EEF1F7;font:800 48px/1 Montserrat,sans-serif}}
.id>div{{min-width:0}}h1{{font-size:clamp(34px,4.1vw,46px)}}a.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:52px;text-decoration:none;margin-top:16px}}
.kpis{{grid-template-columns:repeat(4,1fr)}}.nextstep .L{{display:inline;padding:0;margin:0;background:none;font:inherit;letter-spacing:normal;text-transform:none}}.nextstep>span:not(.L) .L{{text-transform:uppercase;letter-spacing:.08em}}
.steps{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}.steps li{{background:var(--teal-soft);border-radius:18px;padding:16px;min-width:0}}.steps em{{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#0059AD;color:#EEF1F7;font-style:normal;font-weight:800;margin-bottom:8px}}.steps p{{margin:4px 0 0}}.steps li:last-child{{background:#041448;color:#EEF1F7}}.steps li:last-child em{{background:#7DB8F2;color:#041448}}
.rec td{{padding:12px 8px;vertical-align:top;border:0}}.rec tr{{border-top:1px solid var(--line)}}.rec td:nth-child(-n+2){{white-space:nowrap}}.rec{{width:100%;border-collapse:collapse}}
.cols{{display:grid;gap:18px}}.pz{{display:block;width:100%;max-width:320px;margin:8px auto}}.pl{{padding-left:26px;margin:10px 0 0}}.pl li{{padding:5px 0;border-bottom:1px solid var(--line)}}.pl li>div{{display:flex;justify-content:space-between;gap:12px}}.pl b{{color:var(--teal)}}.pl i{{font-style:normal;color:var(--muted);text-align:right;white-space:nowrap}}
.srcs{{columns:2;padding-left:20px}}.srcs a{{display:inline-block;padding:6px 0}}.last{{background:#041448!important;color:#EEF1F7}}.last h2,.last .lead{{color:#EEF1F7}}.last .contact{{color:#7DB8F2;font-weight:700;overflow-wrap:anywhere}}.last .contact a{{color:#7DB8F2;display:inline-block;padding:8px 0}}.afs-langs{{margin:18px 0}}
@media(min-width:860px){{.cols{{grid-template-columns:1fr 1fr}}}}@media(max-width:860px){{.steps,.kpis{{grid-template-columns:1fr 1fr}}.kpis .kpi{{grid-column:auto!important}}}}
@media(max-width:640px){{.initials{{width:104px;height:104px;font-size:36px}}.steps{{grid-template-columns:1fr}}.srcs{{columns:1}}.rec tr{{display:block;padding:12px 0}}.rec td{{display:block;padding:2px 0;white-space:normal!important}}a.btn{{width:100%}}}}</style>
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
        <div><p class="eyebrow">{t("Player CV")}</p><h1>Juma Issa Abushiri</h1><p class="sub">{t("Left-footed winger · Young Africans · Tanzania under-20 · aged 18")}</p><p class="sub"><b>{t("Best on the right, coming inside onto his left foot")}</b></p></div></div>
      {verd}
      {CTA}
    </div>
    <div class="card means" style="display:block;margin-top:0">{means}</div>
  </div>
  <div class="kpis">{kp}</div>
  <ul class="jump" aria-label="Jump to section"><li><a href="#route">{t("His route")}</a></li><li><a href="#record">{t("His record")}</a></li><li><a href="#game">{t("His game")}</a></li><li><a href="#trial">{t("Trial")}</a></li><li><a href="#sources">{t("Sources")}</a></li></ul>
</section>
<section id="route" class="sec"><p class="eyebrow">{t("His route")}</p><h2>{t("From Fountain Gate to a trial at Palmeiras")}</h2><p class="lead">{t("A school football scholarship, then league minutes at 17, then a scout's screen in West Africa.")}</p><ol class="steps">{steps}</ol></section>
<section id="record" class="sec"><p class="eyebrow">{t("His record")}</p><h2>{t("Goals for club and country")}</h2><p class="lead">{t("Newest first. Only matches where an official record or a match report confirms his part.")}</p><table class="rec"><tbody>{tbl}</tbody></table></section>
<section id="game" class="sec"><p class="eyebrow">{t("His game")}</p><h2>{t("Dribbling and delivery lead the way")}</h2>
<p class="how">{t("How to read: a longer slice is a higher grade out of 10, from 4 at the centre to 8 at the edge. The dashed ring is 7. Match each number to the list.")}</p>
<div class="cols"><div class="card"><h3>{t("Four areas")}</h3>{pizza([x[1] for x in A4],[N,B,N,B])}{leg(A4)}</div><div class="card"><h3>{t("Ten qualities of a winger")}</h3>{pizza([x[1] for x in W],[x[2] for x in W])}{leg(W)}</div></div>
<p class="how">{t("Early signal: graded on 26 December 2026 from official records, press reports and our September report. Full matches are the next review.")}</p></section>
<section id="fit" class="sec"><p class="eyebrow">{t("Where he fits")}</p><h2>{t("A right winger in a front three")}</h2><ul class="ticks">{li(["Teams that attack space quickly and want width on both sides.","Coaches who give a young winger freedom wide and clear rules near the box.","Sides that value set pieces: he scored from a corner and tested the goalkeeper from a free-kick."])}</ul></section>
<section id="trial" class="sec"><p class="eyebrow">{t("The trial at Palmeiras")}</p><h2>{t("What has been agreed")}</h2><ul class="ticks">{li(["He is expected in early February 2027, according to ge.globo and UOL. His club had spoken of the end of December.","His visa has been issued.","He is due to play for the under-20s in an unofficial competition.","If the trial goes well, Palmeiras would buy a percentage of his rights, with an option on more.","FIFA allows a trial of up to eight weeks per season for players aged 21 and under."])}</ul></section>
<section id="sources" class="sec"><p class="eyebrow">{t("Sources")}</p><h2>{t("Where the facts come from")}</h2><p>{t("Opened on 26 December 2026.")}</p><ul class="srcs" translate="no">{src}</ul></section>
<section id="contact" class="sec last"><h2>{t("Who else should you be watching in East Africa?")}</h2><p class="lead">{t("Tell us the position and age group you need, and we will send you our East Africa watchlist.")}</p>{CTA}<p class="contact" translate="no"><a href="mailto:andrewrukidi@gmail.com">andrewrukidi@gmail.com</a> · <a href="https://wa.me/254723859787">+254 723 859 787</a></p><p>{t("Produced by Afritech Sports Technology and Innovation Group Limited.")}</p></section>
</main></div>
</body></html>
'''
(ROOT/'juma-abushiri').mkdir(exist_ok=True)
(ROOT/'juma-abushiri/index.html').write_text(out,encoding='utf-8')
for i,c in enumerate(('fr','pt','sw'),1):
    f=ROOT/'i18n'/f'{c}.json';raw=f.read_text(encoding='utf-8');d=json.loads(raw);new=[k for k in EN if k not in d]
    for k in new: d[k]=EN[k][i].replace("'",'’') if c=='fr' else EN[k][i]
    if new: f.write_text(json.dumps(d,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    print(c,len(new),'added; kept existing:',[(k,d[k]) for k in EN if d[k]!=EN[k][i]])
