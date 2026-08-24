|     | A   | network | theory |     | analysis | of football |     | strategies |     |     |     |     |
| --- | --- | ------- | ------ | --- | -------- | ----------- | --- | ---------- | --- | --- | --- | --- |
JavierLo´pezPen˜a∗andHugoTouchette†
November27,2024
2102 nuJ 82  ]OC.htam[  1v4096.6021:viXra
Abstract Fortunately, it seems that the situation is changing. In re-
centyears,startingwiththeUEFA2008EuroCup,anun-
Weshowcaseinthispapertheuseofsometoolsfromnet- precedentedamountofstatisticaldatahasbeenmadepub-
| worktheorytodescribethestrategyoffootballteams. |     |     |     |     | Us- |                |                                        |     |     |     |     |     |
| ----------------------------------------------- | --- | --- | --- | --- | --- | -------------- | -------------------------------------- | --- | --- | --- | --- | --- |
|                                                 |     |     |     |     |     | licaftergames. | Thereleaseofsignificantlylargeramounts |     |     |     |     |     |
ing passing data made available by FIFA during the 2010 of data opens up the way for building new and more de-
WorldCup,weconstructforeachteamaweightedanddi- tailed analyses of football. Some recent attempts in this
| rected network | in which | nodes | correspond | to players | and |     |     |     |     |     |     |     |
| -------------- | -------- | ----- | ---------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
directioncanbefoundin[4–9].
arrowstopasses.Theresultingnetworkorgraphprovidesa Herewefocusonfindingaquantifiablerepresentation
directvisualinspectionofateam’sstrategy,fromwhichwe ofateam’sstyleusingnetworktheory. Allrenownedfoot-
can identify play pattern, determine hot-spots on the play ball teams in history have displayed a recognizable foot-
andlocalizepotentialweaknesses. Usingdifferentcentral- printintheirgame-play,whichhasalwaysbeenthoughtof
itymeasures,wecanalsodeterminetherelativeimportance
|     |     |     |     |     |     | as something | observed | by  | football | experts | rather | than de- |
| --- | --- | --- | --- | --- | --- | ------------ | -------- | --- | -------- | ------- | ------ | -------- |
ofeachplayerinthegame,the‘popularity’ofaplayer,and scribedbygamestatistics. Torevealthisfootprint,weuse
theeffectofremovingplayersfromthegame. the passing distribution of a team to construct a weighted
andorientednetwork,withnodescorrespondingtoplayers
|     |     |     |     |     |     | and weighted | arrows | to  | the number | of  | successful | passes |
| --- | --- | --- | --- | --- | --- | ------------ | ------ | --- | ---------- | --- | ---------- | ------ |
1 Introduction
|     |     |     |     |     |     | between | players. | By attaching |     | each | node to | the tactical |
| --- | --- | --- | --- | --- | --- | ------- | -------- | ------------ | --- | ---- | ------- | ------------ |
positioningoftheteam,wethenobtainanimmediatepic-
Graphsornetworksariseinthestudyofavarietyofprob-
|               |                    |     |               |     |           | ture of the | team’s | style, | which | can profitably |     | be used to |
| ------------- | ------------------ | --- | ------------- | --- | --------- | ----------- | ------ | ------ | ----- | -------------- | --- | ---------- |
| lems, ranging | from technological |     | and transport |     | issues to |             |        |        |       |                |     |            |
observeoverusedandunderusedareasofthepitchortode-
| social phenomena | and | biological | problems | [1–3]. | Their |     |     |     |     |     |     |     |
| ---------------- | --- | ---------- | -------- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- |
tectpotentialperformanceproblemsbetweencertainplay-
prevalenceissuchthatarichmathematicaltheoryhasbeen
ers. Bycomputingcertainnetworkinvariants,suchascen-
developedaroundthem,notablybyEuler,inrelationtothe
tralitymeasures,wecanalsoanalyzeateam’sperformance
Ko¨nigsbergbridgeproblem,Erdo¨sandmanyothers.
|     |     |     |     |     |     | as well as | the contributions |     | of  | each of | its players. | These |
| --- | --- | --- | --- | --- | --- | ---------- | ----------------- | --- | --- | ------- | ------------ | ----- |
Intheworldofsports,teamsportsinvolvingpassesbe-
measuresyield,aswillbeseen,alotofusefulinformation
| tween players | provides | one with | interesting | examples | of  |     |     |     |     |     |     |     |
| ------------- | -------- | -------- | ----------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
despitetherelativelysmallsize(11players)ofpassingnet-
| networks. | Ourgoalinthispaperistoshowhowthemathe- |     |     |     |     |     |     |     |     |     |     |     |
| --------- | -------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
works.
maticaltheoryofnetworkscanbeusedtoanalyzestatistical
informationofteamsportsandmeasuretheperformanceof
ateamanditsplayers. Asaproofofconcept,weapplyour 2 The network of a football team
ideastoconstructanetworkanalysisofsomeoftheteams
participatinginthefootball2010WorldCup.
|     |     |     |     |     |     | We define | the passing | network |     | of a team | as  | the network |
| --- | --- | --- | --- | --- | --- | --------- | ----------- | ------- | --- | --------- | --- | ----------- |
Arguablythemostpopularsportintheworld,football containing the team’s players as nodes and connecting ar-
(soccer forourAmericanreaders)hastraditionallylagged rowsbetweentwoplayersweightedbythesuccessfulnum-
behindothersports,suchasbaseballorbasketball,interms berofpassescompletedbetweenthem. Althoughnetworks
ofstatisticalinformationmadeavailableaftergames. The are, technically speaking, only topological in nature, we
| unique nature | of football | games, | with their | constant | ball |                 |         |     |           |     |             |          |
| ------------- | ----------- | ------ | ---------- | -------- | ---- | --------------- | ------- | --- | --------- | --- | ----------- | -------- |
|               |             |        |            |          |      | use the passing | network |     | as a tool | for | visualizing | a team’s |
flowandcomparativelylowscorescomparedtoothersports, strategybyfixingitsnodesinpositionsroughlycorrespond-
makes simple statistics such as assists or number of goals ingtotheplayers’formationonthepitch(seeFigure1).
| insufficient | as measures | of team | and player | performance. |     |     |     |     |     |     |     |     |
| ------------ | ----------- | ------- | ---------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
Thepassingnetworkisbyallmeansanoversimplifica-
|             |                 |            |         |         |         | tion of a | football | game, | as players | do  | not remain | in static |
| ----------- | --------------- | ---------- | ------- | ------- | ------- | --------- | -------- | ----- | ---------- | --- | ---------- | --------- |
| ∗Department | of Mathematics, | University | College | London. | E-mail: |           |          |       |            |     |            |           |
j.lopezpena@ucl.ac.uk positionsduringgames. However,thenetwork,withitsar-
†SchoolofMathematicalSciences. QueenMaryUniversityofLon- rows represented in various thickness and hue, does pro-
don.E-mail:h.touchette@qmul.ac.uk vides an immediate insight into a teams’ tactics. It can

Figure1: PassingnetworksfortheNetherlandsandSpaindrawnbeforethefinalgame,usingthepassingdataandtactical
formationsofthesemi-finals.
be used, for example, to determine areas of the pitch that players in the field. For some computations we will also
arefavoredorneglected, whethertheteamtendstouseor usethenon-weightedadjacencymatrixE =(ε ),where
ij
| abuse short | distance or long | distance | passes, |     | and whether |     |     |     |     |     |     |     |
| ----------- | ---------------- | -------- | ------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
(cid:40)
a player is not intervening enough in a game. The net- 1 ifA (cid:54)=0
|                                                  |     |     |     |     |     |     | ε   | =   |       | ij  |     |     |
| ------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
| workcanalsobeusedbyateamtodetectunder-performing |     |     |     |     |     |     |     | ij  |       |     |     |     |
|                                                  |     |     |     |     |     |     |     |     | 0 ifA | =0. |     |     |
ij
players,fixweakspots,detectpotentialproblemsbetween
| teammates | who are not | passing | the ball | as often | as their |            |     |        |           |     |          |            |
| --------- | ----------- | ------- | -------- | -------- | -------- | ---------- | --- | ------ | --------- | --- | -------- | ---------- |
|           |             |         |          |          |          | An example | of  | global | invariant | is  | the node | connectiv- |
positiondictates,aswellastodetectweaknessesinrivals. ity,definedastheminimumnumberofnodesoneneedsto
This basic visual analysis can be made more quantita- removeinanetworktomakeitdisconnected. Bythevery
tivebycomputingglobalnetworkinvariants,whichcharac-
natureoffootballgames,thisisnotagoodinvarianttocon-
terizeateamasawhole,orlocalinvariants,whichprovide siderbecausethepassingnetworkofateamisusuallyvery
| insightaboutindividualplayers. |     |     | Thecomputationofsome |     |     |             |           |     |      |       |           |           |
| ------------------------------ | --- | --- | -------------------- | --- | --- | ----------- | --------- | --- | ---- | ----- | --------- | --------- |
|                                |     |     |                      |     |     | close to be | complete, | and | thus | has a | very high | degree of |
oftheseinvariantsisdescribedinthenextsection. Theyall node connectivity. More useful is the edge connectivity,
relyonthe(weighted)adjacencymatrixA,havingasentry definedastheminimumnumberofedgesoneneedstore-
A thenumberofpassesfromplayeritoplayerj.
| ij  |     |     |     |     |     | move to | make the | network | disconnected. |     | This | gives us a |
| --- | --- | --- | --- | --- | --- | ------- | -------- | ------- | ------------- | --- | ---- | ---------- |
Theweight(numberofpasses)willbeusedasamea- goodmeasureofthegame-playrobustness,asitrepresents
sureofthestrengthofanarrowinthenetworkandalsoto the smallest number of passes that need to be intercepted
defineanotionofdistancebetweenplayers.
|     |     |     |     | Thisdistance |     | to interrupt | a team’s | ‘natural | flow’ | and | to isolate | a subset |
| --- | --- | --- | --- | ------------ | --- | ------------ | -------- | -------- | ----- | --- | ---------- | -------- |
d is defined precisely as the geodesic distance given by of its players, either by preventing the ball from reaching
ij
thelengthoftheshortestpathconnectingthenodesiandj,
|     |     |     |     |     |     | them or, | if the edge | connectivity |     | is computed |     | without the |
| --- | --- | --- | --- | --- | --- | -------- | ----------- | ------------ | --- | ----------- | --- | ----------- |
wherethelengthofapathisobtainedbyaddingthelengths passes’ directions, by completely isolating them from the
| l ofthearrowsaccordingto |     |     |     |     |     | restoftheirteammates. |     |     |     |     |     |     |
| ------------------------ | --- | --- | --- | --- | --- | --------------------- | --- | --- | --- | --- | --- | --- |
ij
(cid:40)
|     |     | 0 ifi=j |     |     |     |          |             |     |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | -------- | ----------- | --- | --- | --- | --- | --- |
|     | l = |         |     |     |     | 3 Player | performance |     |     |     |     |     |
|     | ij  | 1       |     |     |     |          |             |     |     |     |     |     |
ifi(cid:54)=j.
Aij
Thelengthofanarrowbetweentwoplayersisconsidered Theindividualcontributionofaplayerinateamcanbein-
ferredfromlocalnetworkinvariantsofthepassingnetwork
| infiniteiftheydonotpasstheballtoeachother. |                |              |             |           | Itisworth   |                     |               |                                   |     |           |           |         |
| ------------------------------------------ | -------------- | ------------ | ----------- | --------- | ----------- | ------------------- | ------------- | --------------------------------- | --- | --------- | --------- | ------- |
|                                            |                |              |             |           |             | and, in particular, |               | from centrality                   |     | measures, | which     | define  |
| noting that                                | our definition | of distance  | does        | not       | need to be  |                     |               |                                   |     |           |           |         |
|                                            |                |              |             |           |             | the relevance       | or popularity |                                   | of  | a player  | according | to dif- |
| symmetric                                  | (i.e., one can | have d ij    | (cid:54)= d | ji ), and | is not nec- |                     |               |                                   |     |           |           |         |
|                                            |                |              |             |           |             | ferentparameters.   |               | Wedefineinthissectionthreeofthese |     |           |           |         |
| essarily correlated                        | with           | the physical | distance    |           | between the |                     |               |                                   |     |           |           |         |
2

measuresanddiscusstheirmeaninginthecontextoffoot- 3.3 Pagerank
ball.
Pagerank centrality, introduced in [11], is a recursive no-
tionof‘popularity’orimportancewhichfollowstheprin-
3.1 Closeness
ciple that ‘a player is popular if he gets passes from other
popular players’. Mathematically, pagerank centrality is
Theclosenesscentralityorclosenessscoreofaplayeriis
definedby
oneofthesimplestnotionofnodecentrality,definedasthe
inverseoftheaveragegeodesicdistanceofthatnodeinthe x =p (cid:88) A jix +q,
i Lout j
network[2]: j(cid:54)=i j
20 whereLout = (cid:80) A isthetotalnumberofpassesmade
C i = (cid:80) j(cid:54)=i d ij + (cid:80) j(cid:54)=i d ji . byplayer j j,pisa k heu j r k isticparameterrepresentingtheprob-
abilitythataplayerwilldecidetogivetheballawayrather
Forsimplicity,wearegivingequalweighttooutgoingand
thankeepitandgoforashothimself,andqisaparameter
incoming passes in this measure, but this can be adjusted
awarding a ‘free’ popularity to each player. Note that the
forbythrowinginarbitraryweightsintotheequation:
pagerankscoreofaplayerdependsonthescoresofallhis
C(cid:48) = 10 . teammates. Asaresult,allpagerankscoresinateammust
i w (cid:80) j(cid:54)=i d ij +(1−w) (cid:80) j(cid:54)=i d ji becomputedatthesametime.
Pagerank centrality roughly assigns to each player the
Theclosenessscoreprovidesadirectmeasurementonhow
probabilitythathewillhavetheballafterareasonablenum-
easyitistoreachaparticularplayerwithinateam. Ahigh
berofpasseshasbeenmade. Ifadditionalprecisionisre-
closeness score corresponds to a small average distance,
quired for this measurement, the probability p can be re-
indicatingawell-connectedplayerwithintheteam.
placed by player-dependent probabilities p , which would
i
makemoresenseifcertainplayersaremorepronetokeep
3.2 Betweenness
the ball than others. In either case, the value of p (or the
p ’s) does not come from the network alone, as it might
A very different notion of centrality is betweenness cen- i
ingeneralbeverydifferentfromoneteamtoanother,and
trality, whichmeasurestheextenttowhichanodelieson
shouldbedeterminedbyheuristics. Asaproofofconcept,
pathsbetweenothernodes[2]. Thisquantityisdefinedas
inouranalysiswewilluseauniformvalueofp=0.85and
thepercentageofshortestpathsthatgothroughplayeri:
q =1foralltheteamsstudied.
C (i)= 1 (cid:88) ni jk
B 90 g
j(cid:54)=k(cid:54)=i jk 4 Clustering and communities
whereni isthenumberofgeodesicpathsfromj tokgo-
jk
Aninterestingaspectoffootballishowtightlyplayersin-
ingthroughiandg isthetotalnumberofgeodesicpaths.
jk
teractinateam. Thenotionofclusteringtellsusprecisely
Thenormalizationfactor1/90ensures0≤C (i)≤1.
B
that: itisameasureofthedegreetowhichnodesinanet-
Betweenness does not measure how well-connected a
worktendtoclustertogether.
playeris,butratherhowtheball-flowbetweenotherplay-
Theclusteringcoefficientofanodeinaweightednet-
ers depends on that particular player i. It thus provides
workwasoriginallydefinedin[12];inouranalysisweuse
a measure of the impact of removing that player from the
aslightmodificationofthatnotion(see[13]foracompar-
game, either by getting a red card or by being isolated by
isonofthedifferentdefinitions)givenby
the rival’s defense. A betweenness score of 0 means, in
particular,thataplayerisnotgettinginvolvedinthegame, (cid:112)
andsocanberemovedwithoutmucheffect. cw = 1 (cid:88) 3 A ij A kj A ki ,
i u (u −1) max(A)
From a tactical point of view, a team should seek be- i i
j,k
tweennessscoresthatareevenlydistributedamongplayers:
(cid:80)
concentrated betweenness scores that are on the high side whereu i = j ε ij isthenumberofpassesmadebyplayer
indicateahighdependenceonfew, tooimportantplayers, i,alsoknownasthevertexout-degree.
whereas well distributed, low betweenness scores are an The clustering coefficient accounts, technically speak-
indicationofawell-balancedpassingstrategy. ing,forthetransitivityofthenetworkbycountingtheper-
Performance indicators based on betweenness central- centageofallpossibletrianglescontainingthenodei. To
ityhavebeenpreviouslyemployedinthecontextofateam’s makethismoreprecise,imaginethatplayerjwantstopass
activity[4].Furtherdetailsonthecomputationofbetween- the ball to player k, but since this passing line is well de-
ness in directed networks with weights can be found in fended,hehastogothroughplayeritoreachplayerk,thus
[10]. makingthepathj → i → k. Ifthisiseasyforthemtodo,
3

i.e., ifthereisahighnumberofpassesfollowingthepath Team P k k cw C Cq
|     |     |     |     |     |     |     |     |     |     |     | u   |     | B   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
j → i → k, thenthistranslatesinahighclusteringscore Argentina 227 4 5 27.9 2.7 8
for player i, the one actingas middle-man. Conversely, if Brazil 321 5 7 26.2 2.0 8
thereisalargeunbalancebetweentheamountofpassesin-
|     |     |     |     |     |     |     | Chile |     | 120 | 0   | 1   | 18.9 | 5.1 6 |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | ---- | ----- |
volvedinteam,thentheclusteringcoefficientwillbelower. England 239 2 3 28.0 3.6 7
Theaverageofallthesecoefficientsgivesustheglobalav-
|     |     |     |     |     |     |     | Germany |     | 220 | 2   | 2   | 24.7 | 4.6 6 |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | ---- | ----- |
erageclusteringcoefficientfortheteam. Ghana 184 3 4 15.5 3.5 8
In addition to studying how clustered or fragmented a Japan 180 1 5 28.9 3.3 8
| team is, | we can | compute | the size | of its | maximal | clique, |           |     |     |     |     |      |       |
| -------- | ------ | ------- | -------- | ------ | ------- | ------- | --------- | --- | --- | --- | --- | ---- | ----- |
|          |        |         |          |        |         |         | KoreaRep. |     | 227 | 3   | 5   | 24.4 | 2.6 8 |
whereacliqueisasub-networkinwhichallthenodesare Mexico 225 0 0 27.2 1.9 7
| linkedbyanarrow. |     | Acliqueinateamrepresentsasubset |     |     |     |     |             |     |     |     |     |      |       |
| ---------------- | --- | ------------------------------- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | ---- | ----- |
|                  |     |                                 |     |     |     |     | Netherlands |     | 266 | 5   | 7   | 29.7 | 1.9 8 |
ofplayersthatareallpairwise-connectedbydirectpasses. Paraguay 103 0 2 20.4 7.5 5
A well connected team will present a very large maximal Portugal 175 3 4 14.6 4.1 7
clique,meaningthatalmosteverybodygetstopasstheball
|     |     |     |     |     |     |     | Slovakia |     | 166 | 3   | 6   | 18.5 | 3.0 7 |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | ---- | ----- |
toeverybodyelse,whereasthesizewillbesmallerformore Spain 417 3 5 30.0 1.9 9
| fragmentedteams. |     | Theanalysisofcliquesisthebasisfor |     |     |     |     |     |     |     |     |     |      |       |
| ---------------- | --- | --------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | ----- |
|                  |     |                                   |     |     |     |     | USA |     | 160 | 1   | 4   | 16.0 | 4.6 7 |
findingcommunitieswithinnetworks.
|     |     |     |     |     |     |     | Uruguay |     | 117 | 2   | 3   | 14.3 | 4.8 6 |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | ---- | ----- |
Ourinitialattemptatstudyingcommunitieswithinfoot-
ballteamshasnotprovidedanyusefulinformation,asthe
|     |     |     |     |     |     |     | Table 1: | Data | for the | teams | in the | round | of 16. P: av- |
| --- | --- | --- | --- | --- | --- | --- | -------- | ---- | ------- | ----- | ------ | ----- | ------------- |
high degree of connectivity paired with the small number erage number of passes; k: edge connectivity; k : undi-
u
of nodes usually results in the existence of a single com- rected connectivity; cw: average clustering; C : average
B
| munitythatincludeseveryplayer. |     |     |     | Thissaid,onemightbe |     |     |              |     |         |         |     |             |            |
| ------------------------------ | --- | --- | --- | ------------------- | --- | --- | ------------ | --- | ------- | ------- | --- | ----------- | ---------- |
|                                |     |     |     |                     |     |     | betweenness; | Cq: | largest | clique. |     | The highest | two values |
abletousesomesuitablevariationofthenotionofcommu- (exceptforclique)arehighlighted.
| nitytoovercomethisinconvenience. |     |     |     | Wewillpostponethe |     |     |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
studyofthisproblemforfuturework.
|     |     |     |     |     |     |     | 5.2 Teamsinthelast16 |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | --- | --- | --- | --- | --- |
Thecentralityandclusteringscoresoftheteamsthatmade
| 5 Results |     | and | analysis |     |     |     |     |     |     |     |     |     |     |
| --------- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ittothelast16stageareshowninTable1.Notethatthebe-
|            |         |         |     |            |                 |     | tweenness | and | clustering | scores | are | expressed | as percent- |
| ---------- | ------- | ------- | --- | ---------- | --------------- | --- | --------- | --- | ---------- | ------ | --- | --------- | ----------- |
| We present | in this | section | the | results of | the computation |     |           |     |            |        |     |           |             |
ofthedifferentmeasurespresentedintheprevioussections ageofthetheoreticalmaximum.
ThemainpointtonoteabouttheseresultsisthatSpain,
fortheteamsthathaveparticipatedinthe2010FIFAWorld
|     |     |     |     |     |     |     | the tournament |     | winner | and | the team | that arguably | played |
| --- | --- | --- | --- | --- | --- | --- | -------------- | --- | ------ | --- | -------- | ------------- | ------ |
Cup. Forreasonsofspace,weonlyanalyzetheteamsthat
havemadeittotheknock-outphase, andfocusespecially thebestfootball,hasthehighestnumberofpasses,cluster-
|              |             |     |          |                  |     |         | ingandsizeofclique. |     |     | Italsohasahigh-endedgeconnec- |     |     |     |
| ------------ | ----------- | --- | -------- | ---------------- | --- | ------- | ------------------- | --- | --- | ----------------------------- | --- | --- | --- |
| on the final | qualifiers, |     | Spain vs | the Netherlands, |     | and the |                     |     |     |                               |     |     |     |
third place qualifiers, Germany vs Uruguay. The passing tivity, while keeping a low betweenness score. All of this
|     |     |     |     |     |     |     | is a reflection | of  | the ‘total | football’ |     | or ‘tiki-taka’ | style of |
| --- | --- | --- | --- | --- | --- | --- | --------------- | --- | ---------- | --------- | --- | -------------- | -------- |
networksandanalysisofotherteamscanbefoundonour
Spain,inwhichwell-connectedplayersconstantlypassthe
website1.
|     |     |     |     |     |     |     | ballaround. | Thisisalsoconfirmedbythepassingnetwork |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | -------------------------------------- | --- | --- | --- | --- | --- |
(seeFigure1)andtheindividualplayers’scores,discussed
5.1 Data
inthenextsubsection.
Thepassingdataforthe2010FIFAWorldCupgameswas Other teams obtaining scores similar to Spain include
theNetherlands(qualifyingsecondinthetournament)and
downloadedfromtheofficialFIFAwebsiteusingacustom
Pythonscript. Thepassingnetworkswerethenconstructed Brazil,followedbyArgentina. Atthelowerend,Paraguay,
withitslowdegreeconnectivityandandhighbetweenness,
| andanalyzedusingSage[14]andNetworkX[15]. |     |     |     |     |     | Graph- |     |     |     |     |     |     |     |
| ---------------------------------------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
appearsasadisconnectedteamrelyingtoomuchonafew
icswerecreatedwithWolframResearch’sMathematica.
| As FIFA | only        | provides | the  | aggregate | data over | all the  | players. |     |     |     |     |     |     |
| ------- | ----------- | -------- | ---- | --------- | --------- | -------- | -------- | --- | --- | --- | --- | --- | --- |
| games,  | the passing | networks | were | computed  | by        | dividing |          |     |     |     |     |     |     |
thenumberofpassesbythetotalnumberofgamesplayed 5.3 SpainvstheNetherlands
| byeachteam. | Thisintroducesartifactsinsomecases. |     |     |     |     | This |          |           |     |            |     |              |          |
| ----------- | ----------------------------------- | --- | --- | --- | --- | ---- | -------- | --------- | --- | ---------- | --- | ------------ | -------- |
|             |                                     |     |     |     |     |      | Tables 2 | to 3 show | the | closeness, |     | betweenness, | pagerank |
issuecanbetakencareofbyconductingaper-gameanaly-
sis,whichwasunfortunatelynotpossibleinourcase. andclusteringscoresoftheplayersofSpainandtheNether-
lands,respectively,intheirformationsusedinthefinal.
1http://www.maths.qmul.ac.uk/˜ht/footballgraphs/ Althoughtherearesomedataartifactsduetotheaver-
|     |     |     |     |     |     |     | aging of | the data | over | several | games | (which | again, would |
| --- | --- | --- | --- | --- | --- | --- | -------- | -------- | ---- | ------- | ----- | ------ | ------------ |
4

|     | Player |     | C   | C (i) |     | x   | cw  | Player |     | C   | C (i) | x   | cw  |
| --- | ------ | --- | --- | ----- | --- | --- | --- | ------ | --- | --- | ----- | --- | --- |
|     |        |     | i   | B     |     | i   | i   |        |     |     | i B   | i   | i   |
Casillas 16.52 0.00 3.29 20.46 Stekelenburg 16.34 0.32 7.63 28.35
Pique 17.32 3.92 11.46 30.70 VanDerWiel 14.43 2.97 9.79 31.39
|     | Puyol |     | 16.32 | 2.86 | 7.92 | 27.12 |     | Heitinga |     | 16.23 | 2.67 | 11.06 | 31.34 |
| --- | ----- | --- | ----- | ---- | ---- | ----- | --- | -------- | --- | ----- | ---- | ----- | ----- |
Iniesta 14.60 0.50 8.54 31.03 Mathijsen 17.30 1.30 10.84 33.22
Villa 8.68 0.50 5.89 23.96 V.Bronckhorst 15.74 1.12 10.07 37.00
|     | Xavi      |     | 18.28 | 1.19 | 14.66 | 46.47 |     | VanBommel |     | 12.46 | 3.08 | 11.19 | 32.36 |
| --- | --------- | --- | ----- | ---- | ----- | ----- | --- | --------- | --- | ----- | ---- | ----- | ----- |
|     | Capdevila |     | 16.54 | 6.12 | 10.56 | 29.91 |     | Kuyt      |     | 7.97  | 1.67 | 9.02  | 27.06 |
|     | Alonso    |     | 17.11 | 1.19 | 12.31 | 41.69 |     | DeJong    |     | 10.95 | 2.73 | 9.28  | 28.36 |
|     | Ramos     |     | 16.45 | 2.41 | 9.02  | 27.05 |     | VanPersie |     | 6.89  | 2.92 | 5.88  | 20.13 |
|     |           |     | 18.55 |      | 12.99 |       |     |           |     |       |      |       | 33.77 |
|     | Busquets  |     |       | 2.41 |       | 35.32 |     | Sneijder  |     | 10.91 | 2.17 | 10.32 |       |
|     | Pedro     |     | 3.42  | 0.00 | 3.35  | 16.75 |     | Robben    |     | 5.91  | 0.16 | 4.91  | 23.91 |
Table 2: Player scores for Spain. The two highest scores Table3: PlayerscoresfortheNetherlands.
arehighlighted.
|     |     |     |     |     |     |     |     | Player |     | C    | C (i) | x    | cw    |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | ---- | ----- | ---- | ----- |
|     |     |     |     |     |     |     |     |        |     |      | i B   | i    | i     |
|     |     |     |     |     |     |     |     | Neuer  |     | 7.58 | 0.37  | 4.74 | 21.54 |
besortedoutbyperformingaper-gameanalysis),theover-
|     |     |     |     |     |     |     |     | Friedrich |     | 9.29 | 3.55 | 10.08 | 24.99 |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | ---- | ---- | ----- | ----- |
allconclusionthatwereachfromtheseresultsisthatthere
|     |     |     |     |     |     |     |     | Khedira |     | 8.70 | 10.58 | 11.38 | 26.31 |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ---- | ----- | ----- | ----- |
isahighcorrelationbetweenhighscoresincloseness,page-
|                                                    |     |              |             |     |          |     |           | Schweinsteiger |     | 10.28 | 13.17 | 17.32 | 27.35 |
| -------------------------------------------------- | --- | ------------ | ----------- | --- | -------- | --- | --------- | -------------- | --- | ----- | ----- | ----- | ----- |
| rankandclustering,whichtendtoconfirmthegeneralper- |     |              |             |     |          |     |           | O¨zil          |     |       |       |       |       |
|                                                    |     |              |             |     |          |     |           |                |     | 7.54  | 4.34  | 10.05 | 22.62 |
| ception                                            | of  | the players’ | performance |     | reported | in  | the media |                |     |       |       |       |       |
|                                                    |     |              |             |     |          |     |           | Podolski       |     | 4.91  | 0.22  | 6.66  | 30.21 |
atthetimeofthetournament.Aremarkableexampleofthis
|             |     |        |             |           |     |          |          | Klose      |     | 0.92 | 0.00 | 2.48 | 14.34 |
| ----------- | --- | ------ | ----------- | --------- | --- | -------- | -------- | ---------- | --- | ---- | ---- | ---- | ----- |
| correlation |     | is the | high scores | displayed |     | by Xavi, | arguably |            |     |      |      |      |       |
|             |     |        |             |           |     |          |          | Trochowski |     | 3.00 | 0.00 | 2.85 | 33.02 |
theleadingplayeroftheSpanishteam.
|     |        |         |       |            |      |      |              | Lahm        |     | 10.60 | 11.83 | 14.65 | 24.56 |
| --- | ------ | ------- | ----- | ---------- | ---- | ---- | ------------ | ----------- | --- | ----- | ----- | ----- | ----- |
|     | On the | Spanish | side, | one should | also | note | that the be- |             |     |       |       |       |       |
|     |        |         |       |            |      |      |              | Mertesacker |     | 10.81 | 3.42  | 13.27 | 26.71 |
tweennessscoresarelowanduniformlydistributed–asign
|     |     |     |     |     |     |     |     | Boateng |     | 6.85 | 3.63 | 6.52 | 19.85 |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ---- | ---- | ---- | ----- |
ofawell-balancedpassingstrategy–andconsistentlyhigh
clusteringscores,showingthatSpainisanextremelywell-
Table4: PlayerscoresforGermany.
connectedteam,inwhichalmostallplayershelpeachother
| byofferingthemselvesaspassingoptions. |     |     |     |     |     | Anexceptionis |     |     |     |     |     |     |     |
| ------------------------------------- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- |
Pedro,whoselowscoresareexplainedbythefactthatheis ence in their connectedness: Germany, with its closeness
aforwardandwasnormallynotplayinggamesfortheiren-
scoresandhighclustering,isoverallmoreconnectedthan
tireduration.Incidentally,notethatforwardscanalmostal- Uruguay. However,asitspagerankscoresarenotasspread
waysbeidentifiedasthoseplayershavingthelowestclose-
outasthoseofUruguay,itseemstobedependingmoreon
ness,betweennessandpagerank,astheyareisolatedplay- theeffortsofafewplayerstopasstheballaround. Lahm
ers waiting to receive passes, as well as players who get andSchweinsteiger,inparticular,areplayingacentralrole
replacedmoreoften.
intheirteam,notdissimilartoXavi’s.
ThescoresoftheDutchteamare,overall,closetothose
| of  | the Spanish |     | team, particularly |     | the clustering, |     | but there |     |     |     |     |     |     |
| --- | ----------- | --- | ------------------ | --- | --------------- | --- | --------- | --- | --- | --- | --- | --- | --- |
are some notable differences. First, there is a clear differ- 6 Further work
| enceinthedensityofpasses,seeninFigure1. |     |     |     |     |     |     | Second,the |     |     |     |     |     |     |
| --------------------------------------- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
Dutch players are not as close to each other (as measured Thepassingnetworksthatwehavepresentedprovideanat-
|     |     |     |     |     |     |     |     | tractive | visual summary |     | or ‘snapshot’ | of a football | team’s |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | -------------- | --- | ------------- | ------------- | ------ |
byC i )andhavepageranksthataremoreevenlydistributed,
thusshowingthatnonehasapredominantroleinthepass- style.Theobviouslimitationofthesenetworksisofcourse
ingscheme. Finally,Figure1showsanunbalanceduseof that they are static. But, as we have seen, they can be
complementedwiththecomputationofcentralitymeasures
thepitch,givingaclearpreferencetotheleftside.
|     |     |     |     |     |     |     |     | that provide  | useful | information | about    | the importance | and           |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------ | ----------- | -------- | -------------- | ------------- |
|     |     |     |     |     |     |     |     | connectedness | of     | individual  | players, | which          | might benefit |
5.4 GermanyvsUruguay
coaches,sportsjournalistsandtheirreaders.
Tables 4 to 5 shows the same data as in the previous sub- Therearemanyadditionalfeaturesthatcouldbeadded
|     |     |     |     |     |     |     |     | tothenetworkstoobtainamoredetailedanalysis. |     |     |     |     | Anim- |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------------- | --- | --- | --- | --- | ----- |
sectionbutnowforGermanyandUruguay.Theformations
usedinthiscasearethoseofthesemifinals. mediateonewouldbetoaddanextranoderepresentingthe
Theresultsforthesetwoteamspointtoamajordiffer- opponent’sgoalandconsidershotsinsteadofpassesforar-
5

Player C C (i) x cw [3] S.Boccaletti, V.Latora, Y.Moreno, M.Chavez, and
|     |     |     |     | i   | B   | i   | i   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Muslera 0.88 1.98 4.62 9.96 D.-U.Hwang. Complexnetworks: Structureanddy-
Godin 1.80 4.20 8.37 11.99 namics. Phys.Rep.,424:175–308,2006.
|     | Gargano |     | 0.76 |     | 0.37 | 2.98 | 7.33 |     |     |     |     |     |     |     |
| --- | ------- | --- | ---- | --- | ---- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- |
[4] J.Duch,J.S.Waitzman,andL.A.N.Amaral.Quanti-
|     | Victorino |     | 1.75 |     | 0.88 | 5.59 | 14.28 |     |     |     |     |     |     |     |
| --- | --------- | --- | ---- | --- | ---- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- |
fyingtheperformanceofindividualplayersinateam
|     | Cavani    |     | 1.61 | 10.22 | 10.22 |      | 13.68 |                     |                           |                                 |     |     |     |     |
| --- | --------- | --- | ---- | ----- | ----- | ---- | ----- | ------------------- | ------------------------- | ------------------------------- | --- | --- | --- | --- |
|     |           |     |      |       |       |      |       | activity.           | PloSOne,5(6):e10937,2010. |                                 |     |     |     |     |
|     | Forlan    |     | 2.08 | 10.29 | 13.12 |      | 15.02 |                     |                           |                                 |     |     |     |     |
|     | A.Pereira |     | 1.90 |       | 3.75  | 9.01 | 16.45 |                     |                           |                                 |     |     |     |     |
|     |           |     |      |       |       |      |       | [5] D.R.Brillinger. |                           | Apotentialfunctionapproachtothe |     |     |     |     |
Perez 2.36 10.63 15.25 19.12 flowofplayinsoccer. J.Quant.Analys.Sports,3(1),
|     | M.Pereira |     | 2.28 |     | 1.51 12.21 |     | 20.07 |     |     |     |     |     |     |     |
| --- | --------- | --- | ---- | --- | ---------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
2007.
|     |         |     | 2.45 |     | 13.12 |     | 19.83 |     |     |     |     |     |     |     |
| --- | ------- | --- | ---- | --- | ----- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
|     | Arevalo |     |      |     | 5.85  |     |       |     |     |     |     |     |     |     |
Caceres 1.34 3.65 5.52 9.51 [6] M. Hughes and I. Franks. Analysis of passing se-
|     |     |     |     |     |     |     |     | quences, | shots | and goals | in  | soccer. | J. Sports | Sci., |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----- | --------- | --- | ------- | --------- | ----- |
23(5):509–14,2005.
|     |     | Table5: | PlayerscoresforUruguay. |     |     |     |     |                |     |            |     |          |            |     |
| --- | --- | ------- | ----------------------- | --- | --- | --- | --- | -------------- | --- | ---------- | --- | -------- | ---------- | --- |
|     |     |         |                         |     |     |     |     | [7] A. Joseph, | N.  | E. Fenton, | and | M. Neil. | Predicting |     |
rowsdirectedatthegoal. Thisconcept,withonenodefor football results using Bayesian nets and other ma-
shotsintargetandoneforwideshots,hasbeenpreviously chine learning techniques. Knowledge-Based Sys.,
19(7):544–553,2006.
usedin[4].
Anotherinterestingaspecttoconsiderwouldbetostudy
[8] J.Luzuriaga.Meanfreepathinsoccerandgases.Eur.
| the | accuracy | of  | passes | by adding | to each | player | a weight |     |     |     |     |     |     |     |
| --- | -------- | --- | ------ | --------- | ------- | ------ | -------- | --- | --- | --- | --- | --- | --- | --- |
J.Phys.,31(5):1071–1076,2010.
takingintoaccounttheprobabilityforapasscomingfrom
| that | player | to be | successful. |     | There are | different | levels of |                 |     |        |           |     |        |     |
| ---- | ------ | ----- | ----------- | --- | --------- | --------- | --------- | --------------- | --- | ------ | --------- | --- | ------ | --- |
|      |        |       |             |     |           |           |           | [9] Y. Yamamoto |     | and K. | Yokoyama. |     | Common | and |
complexitythatonemightwanttogetintohere,asnotall unique network dynamics in football games. PloS
| passes | are | equally | likely | to succeed | or  | fail. But, | as a first |     |     |     |     |     |     |     |
| ------ | --- | ------- | ------ | ---------- | --- | ---------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
One,6(12),2011.
| approximation, |     |     | one might | just | want to | use the | percentage |     |     |     |     |     |     |     |
| -------------- | --- | --- | --------- | ---- | ------- | ------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
ofcompletedpassesasameasurementofaccuracy. [10] T. Opsahl, F. Agneessens, and J. Skvoretz. Node
Finally, let us mention that the defensive strength of a centralityinweightednetworks: Generalizingdegree
|                                        |       |      |                 |     |        |       |             | andshortestpaths.          |     | SocialNetworks,             |     | 32(3):245–251,   |     |     |
| -------------------------------------- | ----- | ---- | --------------- | --- | ------ | ----- | ----------- | -------------------------- | --- | --------------------------- | --- | ---------------- | --- | --- |
| team                                   | could | also | be incorporated |     | in the | model | by tracking |                            |     |                             |     |                  |     |     |
| passinginterceptionsandrecoveredballs. |       |      |                 |     |        |       |             | 2010.                      |     |                             |     |                  |     |     |
|                                        |       |      |                 |     |        |       |             | [11] S.BrinandL.Page.      |     | Theanatomyofalarge-scalehy- |     |                  |     |     |
| Acknowledgements                       |       |      |                 |     |        |       |             | pertextualWebsearchengine. |     |                             |     | Comp.Net.andISDN |     |     |
Sys.,30(1-7):107–117,1998.
WethankJ.J.MereloGu¨ervo´sforintroducingustothepos-
|          |     |       |         |        |        |         |              | [12] A. Barrat, | M.  | Barthe´lemy,     |     | R. Pastor-Satorras, |     | and    |
| -------- | --- | ----- | ------- | ------ | ------ | ------- | ------------ | --------------- | --- | ---------------- | --- | ------------------- | --- | ------ |
| sibility | of  | using | network | theory | in the | context | of football, |                 |     |                  |     |                     |     |        |
|          |     |       |         |        |        |         |              | A. Vespignani.  |     | The architecture |     | of complex          |     | weigh- |
C.ClanetforinvitingustotheEuromechPhysicsofSports
|     |     |     |     |     |     |     |     | ted networks. |     | Proc. | Nat. | Acad. | Sci. | (USA), |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | --- | ----- | ---- | ----- | ---- | ------ |
Conferenceandencouragingustowritedowntheresultsof
101(11):3747–52,2004.
| our                                    | analysis | as  | a paper, | and | L. Mahadevan | for         | suggesting |                    |     |          |       |         |       |        |
| -------------------------------------- | -------- | --- | -------- | --- | ------------ | ----------- | ---------- | ------------------ | --- | -------- | ----- | ------- | ----- | ------ |
| tostudycommunitieswithinfootballteams. |          |     |          |     |              | Wealsothank |            |                    |     |          |       |         |       |        |
|                                        |          |     |          |     |              |             |            | [13] J. Sarama¨ki, | M.  | Kivela¨, | J.-P. | Onnela, | Kimmo | Kaski, |
FIFAformakingthepassingdatapubliclyavailableduring andJ.Kerte´sz.Generalizationsoftheclusteringcoef-
thedurationoftheWorldCupandafterwards. Theworkof ficienttoweightedcomplexnetworks. Phys.Rev.E,
J.Lo´pezPen˜awassupportedbyanEUMarie-Curiefellow-
75(2),2007.
ship(PIEF-GA-2008-221519)andaSpanishMCIMgrant
(MTM2010-20940-C02-01). [14] W. A. Stein et. al. Sage Mathematics Software (Ver-
sion5.0.1).2012.http://www.sagemath.org.
References [15] A. A. Hagberg, D. A. Schult, and P. J. Swart. Ex-
ploringnetworkstructure,dynamics,andfunctionus-
[1] T.G.Lewis. NetworkScience: TheoryandPractice. ing NetworkX. In Proceedings of the 7th Python
|     |     |     |     |     |     |     |     | in Science | Conference |     | (SciPy2008), |     | pages | 11–15, |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | ---------- | --- | ------------ | --- | ----- | ------ |
JohnWileyandSons,2009.
Pasadena,CAUSA,2008.
[2] M.E.J.Newman.Networks:AnIntroduction.Oxford
UniversityPress,2010.
6