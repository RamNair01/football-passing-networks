OriginalArticle
ProcIMechEPartP:
JSportsEngineeringandTechnology
| Performance |     |     | Analysis |     |     | Tool | for | network |     |     | 2016,Vol.230(3)158–170 |     |
| ----------- | --- | --- | -------- | --- | --- | ---- | --- | ------- | --- | --- | ---------------------- | --- |
(cid:2)IMechE2015
Reprintsandpermissions:
| analysis |     | on  | team | sports: |     | A   | case | study |     |     |     |     |
| -------- | --- | --- | ---- | ------- | --- | --- | ---- | ----- | --- | --- | --- | --- |
sagepub.co.uk/journalsPermissions.nav
DOI:10.1177/1754337115597335
| of FIFA       |        | Soccer         |            | World |          | Cup     | 2014      |           |        |           | pip.sagepub.com |     |
| ------------- | ------ | -------------- | ---------- | ----- | -------- | ------- | --------- | --------- | ------ | --------- | --------------- | --- |
|               |        | Clemente1,2,3, |            |       |          |         | Silva4,5, |           |        |           |                 |     |
| Filipe        | Manuel |                |            |       | Frutuoso |         |           | Fernando  | Manuel | Lourencxo |                 |     |
| Martins1,2,4, |        | Dimitris       | Kalamaras6 |       |          | and Rui | Sousa     | Mendes1,2 |        |           |                 |     |
Abstract
The study of teammates’ interaction on team sports has been growing in the last few years. Nevertheless, no specific
software has been developed so far to do this in a user-friendly manner. Therefore, the aim of this study was to intro-
duceasoftwarecalledthePerformanceAnalysisToolthatallowstheuser toquickly record theteammates’interaction
andautomaticallygeneratetheoutputsinadjacencymatricesthatcanthenbeimportedbysocialnetworkanalysissoft-
ware such as SocNetV. Moreover, it was also the aim of this study to process the data in a real-life scenario, thus the
seven matches of the German national soccer team in the FIFAWorld Cup 2014 were used to test the software and
then compute the network metrics. A dataset of 3032 passes between teammates in seven soccer matches was gener-
ated with the Performance Analysis Tool software, which permitted a study of the network structure. The analysis of
variance of centrality metrics between different tactical positions was made. The two-way multivariate analysis of var-
iance revealed that the strategic position (g=1:305; F=24.394; p=0.001; h2=0:652; large effect size) had significant
p
main effects on the centrality measures. No statistical differences were found in the phase of competition (g=0:003;
F=0.097;p=0.907;h2=0:003;verysmalleffectsize).ThenetworkapproachrevealedthattheGermannationalsoccer
p
team basedtheirattackingprocessonpositionalattacksandnotincounter-attack,andthemidfielderswerethepromi-
nent players followed by the central defenders. The Performance Analysis Tool software allowed the user to quickly
identifytheteammates’interactionsandextractthenetworkdataforprocessandanalysis.
Keywords
Matchanalysis,software,graphicalapplication,graphicaluserinterface,Germannationalteam
Datereceived:24March2015;accepted:30June2015
| Introduction           |                 |               |                |             |       |              |      | data.6–8Suchanalysisdependsonahumanoperatorto |                    |     |            |                  |
| ---------------------- | --------------- | ------------- | -------------- | ----------- | ----- | ------------ | ---- | --------------------------------------------- | ------------------ | --- | ---------- | ---------------- |
|                        |                 |               |                |             |       |              |      | perform                                       | the observation    | and | to codify, | thus in some     |
| The dynamic            |                 | nature        | of             | team sports |       | leads        | to a |                                               |                    |     | time.9     |                  |
|                        |                 |               |                |             |       |              |      | cases this                                    | takes long periods |     | of         | Despite the time |
| cooperation–opposition |                 |               | relationship.1 |             | For   | this reason, |      |                                               |                    |     |            |                  |
| analysis               | of both         | relationships |                | is          | truly | relevant     | to   |                                               |                    |     |            |                  |
| increase               | the possibility |               | of overcoming  |             | the   | opponent,    |      |                                               |                    |     |            |                  |
1DepartmentofEducation,CoimbraCollegeofEducation,Polytechnic
| exploring | their | weaknesses |     | and | avoiding |     | their |     |     |     |     |     |
| --------- | ----- | ---------- | --- | --- | -------- | --- | ----- | --- | --- | --- | --- | --- |
InstituteofCoimbra,Coimbra,Portugal
strengths.2Thisprocessofanalysisisusuallydefinedin 2ASSERT,RoboCorp,IIA,PolytechnicInstituteofCoimbra,Coimbra,
| thesports | field | as match | analysis.3 | In  | recentdecades, |     | a   |     |     |     |     |     |
| --------- | ----- | -------- | ---------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- |
Portugal
3FacultyofSportSciencesandPhysicalEducation,UniversityofCoimbra,
| set of alternatives |          | have   | been    | proposed | to       | process | the |                  |     |     |     |     |
| ------------------- | -------- | ------ | ------- | -------- | -------- | ------- | --- | ---------------- | --- | --- | --- | --- |
| match               | analysis | and to | augment | the      | coaches’ | percep- |     | Coimbra,Portugal |     |     |     |     |
4Delegaxca˜odaCovilha˜,InstitutodeTelecomunicaxco˜es,Coimbra,Portugal
tions about the individual and collective performance 5UniversityofBeiraInterior,Covilha˜,Portugal
| oftheplayers.4 |             |     |          |      |           |     |        | 6NewMediaNetworkSynapsisS.A.,Athens,Greece |     |     |     |     |
| -------------- | ----------- | --- | -------- | ---- | --------- | --- | ------ | ------------------------------------------ | --- | --- | --- | --- |
| The            | most common |     | analysis | used | worldwide | is  | tradi- |                                            |     |     |     |     |
tional notational analysis based on an observational Correspondingauthor:
process.3,5 This kind of process uses the codification FilipeManuelClemente,DepartmentofEducation,CoimbraCollegeof
Education,PolytechnicInstituteofCoimbra,RuaDomJoa˜oIIISolum,
| approach | to classify |     | individual | actions | or  | collective |     |     |     |     |     |     |
| -------- | ----------- | --- | ---------- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- |
3030-329Coimbra,Portugal.
| behaviors | of players |     | and then | extract | the | statistical |     |     |     |     |     |     |
| --------- | ---------- | --- | -------- | ------- | --- | ----------- | --- | --- | --- | --- | --- | --- |
Email:Filipe.clemente5@gmail.com

| Clementeetal. |     |     |     |     |     |     |     |     |     |     |     |     | 159 |
| ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
taken, the process is relatively user-friendly and over social network analysis was used to classify the promi-
the years different software tools have been created to nent player in the UEFA Cup 2008 and to associate
opinions.22
do this, such as Prozone-Amisco, Noldus, the network output with the coaches’
LongoMatch,10 FutSat11 or SoccerEye.12 In the last Lately, in the FIFA World Cup 2010, social network
decade,the advanceof technological instruments (mul- analysis was used to identify prominent players in the
tiple camera systems, Global Positioning System finalsandtheresultsweresimilar;Xavi(amidfielderin
|           |            |              |     |         |     |             | the Spanish | Team) | had | the | highest | centrality | val- |
| --------- | ---------- | ------------ | --- | ------- | --- | ----------- | ----------- | ----- | --- | --- | ------- | ---------- | ---- |
| (GPS), or | electronic | transmitting |     | devices |     | (ETDs)) has |             |       |     |     |         |            |      |
provided some new alternatives for the match analysis ues.25,26 Using a general approach to study network in
process. Multiple cameras (automatic video tracking football,itwasfoundthatgreatervaluesofdensityand
(AVT)) may track the players’ trajectories (motion smaller values of heterogeneity led to the best perfor-
analysis) and moreover identify individual actions and mance in the Premier Football League.23 Lately, the
collective behavior of team players (notational analy- centralitymetricsofnetworkhavebeenusedtoidentify
sis).10 There are some commercial systems that employ the patterns of play of teams, identifying the players
|                 |     |        |       |              |     |          | who had | a major | participation |     | in building |     | attacks and |
| --------------- | --- | ------ | ----- | ------------ | --- | -------- | ------- | ------- | ------------- | --- | ----------- | --- | ----------- |
| such technology |     | in the | field | of football: | (1) | ProZone- |         |         |               |     |             |     |             |
theplayerswhoaremoreinvolved.27,28
| Amisco | (http://www.prozonesports.com), |     |     |     |     | (2) Chukyo |     |     |     |     |     |     |     |
| ------ | ------------------------------- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
University (not-commercial), (3) Hiroshima College of Despite this massive evolution in team sports analy-
Sciences (not-commercial), (4) Datatrax (http:// sis, no specific software to analyze the teammates’
www.datatrax.com), (5) Tracab (http://www.tracab.he cooperation(oneofthemainpointsofanalysis)froma
|              |     |         |            |     |          |       | network point |     | of view | has been | developed |     | so far. In |
| ------------ | --- | ------- | ---------- | --- | -------- | ----- | ------------- | --- | ------- | -------- | --------- | --- | ---------- |
| gogroup.com) |     | and (6) | University | of  | Campinas | (not- |               |     |         |          |           |     |            |
commercial). GPS may track the players’ trajectories fact, there is a general software to compute the social
|              |           |     |          |     |         |            | network | metrics | such | as  | SocNetV, | AllegroGraph, |     |
| ------------ | --------- | --- | -------- | --- | ------- | ---------- | ------- | ------- | ---- | --- | -------- | ------------- | --- |
| (time–motion | analysis) |     | but does | not | provide | individual |         |         |      |     |          |               |     |
and collective information about the technical and tac- Automap, EgoNet, Gephi, GraphStream or
tical performance of players.13 The companies that NetworkKit.Nevertheless,suchsoftwareisnotspecific
forsportsandneedsadjacencymatricesthatcomefrom
| have employed |     | such | technology | are | as  | follows: (1) |     |     |     |     |     |     |     |
| ------------- | --- | ---- | ---------- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
Catapult-GPSport (http://www.catapultsports.com) teammates’ analysis calculated using regular software
|     |     |     |     |     |     |     | (such as | Excel) | or engineering |     | software |     | (MATLAB). |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------ | -------------- | --- | -------- | --- | --------- |
and(2)STATSportsViperPod(http://www.statsports.ie).
Finally, ETDs that can also track the players’ trajec- Thus, the sports community needs a specific user-
|              |     |           |            |           |          |            | friendly software |           | tool     | that | automatically |       | exports the |
| ------------ | --- | --------- | ---------- | --------- | -------- | ---------- | ----------------- | --------- | -------- | ---- | ------------- | ----- | ----------- |
| tories but   | not | codify    | individual | actions   | and      | collective |                   |           |          |      |               |       |             |
|              |     |           |            |           |          |            | adjacency         | matrices, | reducing |      | the time      | spent | in data     |
| behaviors.14 | The | companies |            | that have | employed | such       |                   |           |          |      |               |       |             |
technologyareasfollows:(1)InMotioObjectTracking processingandmakingtheobservationalprocess easier
forsportsoperators.
| BV (http://www.inmotio.eu), |     |     |     | (2) Citech | Holdings | Pty |     |     |     |     |     |     |     |
| --------------------------- | --- | --- | --- | ---------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
Ltd (http://www.citechholdings.com) and (3) Viper Therefore,theaimofthisstudywastointroducethe
|                |     |                             |     |     |     |             | new Performance |     | Analysis | Tool | (PATO) |     | and describe |
| -------------- | --- | --------------------------- | --- | --- | --- | ----------- | --------------- | --- | -------- | ---- | ------ | --- | ------------ |
| Live Streaming |     | (http://www.statsports.ie). |     |     |     | The systems |                 |     |          |      |        |     |              |
that collect the two-dimensional and three-dimensional its possibilities for the scientific community in sports
|             |     |       |              |     |              |       | analysis. Moreover, |     | and | in order | to  | prove | its accuracy, |
| ----------- | --- | ----- | ------------ | --- | ------------ | ----- | ------------------- | --- | --- | -------- | --- | ----- | ------------- |
| coordinates | and | track | the players’ |     | trajectories | (AVT, |                     |     |     |          |     |       |               |
PATOwasusedintheanalysisoftheGermannational
| GPS, ETD) | make | time–motion |     | analysis |     | possible.15 |     |     |     |     |     |     |     |
| --------- | ---- | ----------- | --- | -------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
Suchanalysisgivesinformationaboutthedistancecov- soccerteamduringtheFIFAWorldCup2014matches
|           |        |          |       |               |     |              | and the outcomes |     | will | be shown |     | in this | study. The |
| --------- | ------ | -------- | ----- | ------------- | --- | ------------ | ---------------- | --- | ---- | -------- | --- | ------- | ---------- |
| ered, the | speed, | the time | spent | in a specific |     | intensity of |                  |     |      |          |     |         |            |
running speed, the distance covered in a specific inten- network metrics will be used to classify the
|         |         |        |               |     |              |     | prominentplayers |     | and | toanalyze | thevariance |     | between |
| ------- | ------- | ------ | ------------- | --- | ------------ | --- | ---------------- | --- | --- | --------- | ----------- | --- | ------- |
| sity of | running | speed, | acceleration, |     | deceleration | and |                  |     |     |           |             |     |         |
teammates.
| changes                                           | in direction.2 |         | Such    | information | gives | coaches      |         |     |     |     |     |     |     |
| ------------------------------------------------- | -------------- | ------- | ------- | ----------- | ----- | ------------ | ------- | --- | --- | --- | --- | --- | --- |
| and analysts                                      | the            | global  | picture | about       | the   | physical     |         |     |     |     |     |     |     |
| demandsofeachtacticalposition,aswellasthespecific |                |         |         |             |       |              | Methods |     |     |     |     |     |     |
| fitness level                                     | of             | players | during  | the match   |       | and training |         |     |     |     |     |     |     |
Sample
sessions.Moreover,itisnowpossibletomeasureteam-
| mates’ cooperation |     | andsynchronization |     |     | and | toclassify |               |     |               |     |          |        |         |
| ------------------ | --- | ------------------ | --- | --- | --- | ---------- | ------------- | --- | ------------- | --- | -------- | ------ | ------- |
|                    |     |                    |     |     |     |            | Seven matches |     | of the German |     | national | soccer | team in |
dynamics.16
patterns of play and organizational the FIFA World Cup 2014 were used to test the soft-
| Computational |     | metrics  | such | as wCentroid,17wStretch |     |           |         |              |     |             |     |          |           |
| ------------- | --- | -------- | ---- | ----------------------- | --- | --------- | ------- | ------------ | --- | ----------- | --- | -------- | --------- |
|               |     |          |      |                         |     |           | wareand | then compute |     | the network |     | metrics. | A dataset |
| Index,18      |     | Lines,19 |      |                         |     | Domain,20 |         |              |     |             |     |          |           |
Sectorial Territorial of 3032 passes between teammates in seven soccer
Attacking Definition Zone21 and Defensive Play Area4 matches enabled a study of network structure.
weredevelopedinthelast5years.
|     |     |     |     |     |     |     | Generally, | without | PATO | and | using | a simple | Excel |
| --- | --- | --- | --- | --- | --- | --- | ---------- | ------- | ---- | --- | ----- | -------- | ----- |
Finally, the study of the social network process in sheet procedure, it takes around 3h to calculate adja-
| team sports | such | as the | match | analysis | approach | has |                |     |          |        |       |     |            |
| ----------- | ---- | ------ | ----- | -------- | -------- | --- | -------------- | --- | -------- | ------ | ----- | --- | ---------- |
|             |      |        |       |          |          |     | cency matrices |     | for each | match. | Using | the | PATO soft- |
community.22,23
been adopted by the scientific One of ware, it was possible to reduce the time for the whole
| thefirst | studies | in team | sports | was made | in  | thebasket- |     |     |     |     |     |     |     |
| -------- | ------- | ------- | ------ | -------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
ofthematch(90min).Nevertheless,italsoallowsadja-
ball context to identify the structure of cooperation cency matrices to be calculated at any time of the
| among French |     | players.24 | Then | in the | football | context, | game. |     |     |     |     |     |     |
| ------------ | --- | ---------- | ---- | ------ | -------- | -------- | ----- | --- | --- | --- | --- | --- | --- |

160 ProcIMechEPartP:JSportsEngineeringandTechnology230(3)
Procedures to analyze the teammates’ interactions. To pro- attack can be defined as the passing sequence of one
cessthenetworkanalysisinteamsports,thefirsttaskis team without interruption of opponents.27 In that
tocodifytheplayers.Inthespecificcaseoffootball,the sense, when a team loses the ball, the unit of attack
positionalrolesofplayerscanbecodifiedfrom1to11. ends. An interception that did not influence the pass
The codification allows observers to reduce the time was not considered a ball lost and then the unit of
taken to identify the players using the software and to attack goes on. Thus, a unit of attack begins when the
also make the characterization of each positional role. team recovers theball andmakes at least onepasstoa
In the present case study, only tactical positions were teammate.Then,theunitofattackendswhentheteam
considered.Thus,whenaplayerwassubstitutedbythe loses the ball by an opponent interception, ball out of
other, the only criterion of adjusting it was to follow play, or game interruption. After recordingthe passing
thecodificationforeachtacticalposition.Insomeother sequence,anadjacencymatrixisbuilt.Thismatrixrep-
cases(liketotrackthespecificplayers),thecodification resentstheconnectionsbetweenanode(player)andan
may change to avoid error of detection. Moreover, the adjacencynode(teammates).29Intheadjacencymatrix,
systemallowstobuildthesumadjacencymatrixinany the pass between members is codified by 1 or more in
time,thuswouldberecommendedtosavetheadjacency the case of more passes in the same direction (such as
matrix and after substitution to reset the PATO in Player3toPlayer4)and0fornopassesbetweenteam-
ordertocontinuethenewmatrixwiththenewvaluesof mates. It is important to note that Player A passing to
theplayerwhoentersinthematch. Player B is not the same as Player B passing to Player
Once a code has been attributed to each player, the A. For this reason, this is classified as a directed graph
next task is to clearly identify the linkage parameter (digraph). If the direction is not a criteria (like a con-
that connects the players. In the specific case of team nection between A and B), the graph is considered
sports, such indicators have been the passes.29 undirected.Inourcase,thedirectionisrelevantandthe
Nevertheless,thereareotherpossibilitiessuchasdefen- numberofpassesledtoaweighteddigraph.Generally,
sive marking or the momentary positional changes the adjacency matrices are not symmetric. We provide
betweenteammates.30Inourspecificstudy,thelinkage anexampleoftheoverallprocessinFigure1.
indicatorwasthepass. Given that in the case of football the passes have
In order to build a proper observation, each unit of directions, this can be classified as weighted directed
attack generated an adjacency matrix. The unit of graphs. For this reason, the links have specific weights
Figure1. Observationalstepsonnetworkanalysis:(1)codifyingtheplayersbythestrategicpositions,(2)passingsequenceofunit
ofattackand(3)adjacencymatrixoftheunitofattack.

| Clementeetal. |                                                         |     |     |     |     |     | 161 |
| ------------- | ------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
| Figure2.      | Exampleofweighteddigraphforasinglematchofafootballteam. |     |     |     |     |     |     |
based on the number of passes. An example can be necessary to generate a user-friendly application to be
observedinFigure2. usedbycoachesandsportsresearchersinanysituation.
For the specific case of this study, a unique Todothat,thefirstcriterionwastoprovidetheoppor-
researcherwithmorethan5yearsofexperiencecarried tunity to the user to choose the number of members to
out the observational process and codification. The visualize in the layout. This step is represented in
researcher was previously trained and was tested in a Figure 3. The layout was codified based on the posi-
| test–retest | procedure | to ensure the | reliability | of data |     |     |     |
| ----------- | --------- | ------------- | ----------- | ------- | --- | --- | --- |
tionalrolesofplayers,thusitwascodifiedfrom1to11
collected from the FIFA World Cup 2014. Cohen’s inthecaseoffootball.
Kappa test adhered to a 25-day interval for re-analysis Thisprocessincreasesthepossibilityofthissoftware
issues.31
to avoid taskfamiliarity For a sample of 15% beingusedforanyteamsport.Afterchoosingthenum-
of the full data, the test–retest had a Kappa value of ber of players that the observer wants to analyze, the
0.84,thusenablingthestudytoproceed.31
regularlayoutofanalysisemergesasshowninFigure4.
|             |          |     |     | The PATO    | format   | allows two teams        | to be analyzed |
| ----------- | -------- | --- | --- | ----------- | -------- | ----------------------- | -------------- |
|             |          |     |     | by the same | observer | in a very user-friendly | fashion.       |
| Introducing | the PATO |     |     |             |          |                         |                |
Todothis,itisonlynecessarytopressthetopbar(red
orblue)toimmediatelychangethecolorandtheteam.
| In orderto | build specific | software | to analyze thecoop- |     |     |     |     |
| ---------- | -------------- | -------- | ------------------- | --- | --- | --- | --- |
erative behavior of teammates in sports, it was Only one team can be viewedat a time, nevertheless to

162 ProcIMechEPartP:JSportsEngineeringandTechnology230(3)
| change               | the codification |          | it is only        | necessary | to change     |       |
| -------------------- | ---------------- | -------- | ----------------- | --------- | ------------- | ----- |
| the team             | in the           | top bar. | This reduces      | the       | likelihood    | of    |
| mistakes             | in the           | case     | of two screens    |           | for each      | team. |
| Moreover,            | the              | size of  | the formatting    | was       | developed     | to    |
| be adjustedformobile |                  |          | devices (infuture |           | updates),thus |       |
onlyoneteamisdisplayedatatime.Tobegintheanal-
ysis,theobserveronlyneedstocodifytheplayersinthe
| field with | their       | number    | and then         | press | the icons   | to     |
| ---------- | ----------- | --------- | ---------------- | ----- | ----------- | ------ |
| record     | the passing | sequence. | Every            | time  | that a      | player |
| icon is    | pressed,    | the       | passing sequence |       | of the unit | of     |
Figure3. Layouttochoosethenumberofplayersthat attack is displayed in the bar below. Please see the fol-
observerwantstoanalyze.
lowingexampleinFigure5.
Figure4. Layouttoperformtheobservationalprocess(examplesfor5and11players).

| Clementeetal. |                              |     |     |     |     |     |     | 163 |
| ------------- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- |
| Figure5.      | Recordingthepassingsequence. |     |     |     |     |     |     |     |
In this example, the passing sequence from player 1 network analysis. Note that the save option only
toplayer2,thentoplayer5andfinallytoplayer10was requires that the user selects the folder where he or she
observed. As can be verified in Figure 5, the sequence wantstosavethematrices,becausethenameofthefiles
can be immediately viewed by the observer and may is created automatically based on the date. This strat-
|         |                 |                   |         | egy ensures | that the | observer does | not need | to divert |
| ------- | --------------- | ----------------- | ------- | ----------- | -------- | ------------- | -------- | --------- |
| also be | changed (in the | case of mistakes) | or even |             |          |               |          |           |
deleted. Once the recording of the passing sequence is attention from observing the game to name files.
finished, it is only necessary to select ‘‘add.’’ Then, the PATOsoftwarewillgenerateatleasttwomatrices’files,
softwarecodifiesthepassingsequenceandconvertsthe one for each team with the following file names:
information into an adjacency matrix. Every time that date_Our.txt and date_Vis.txt (our team and visiting
the observer wants to codify a given unit of attack team).Formore detailsofPATOoptions,seetheiruse
basedonaspecialevent,heorsheonlyneedstochoose cases diagram in Figure 6. For example, this software
|              |                |          |                  | also allows | a video of | a game to | be loaded to | be ana- |
| ------------ | -------------- | -------- | ---------------- | ----------- | ---------- | --------- | ------------ | ------- |
| the specific | event (special | or goal) | before selecting |             |            |           |              |         |
‘‘add.’’ The special event may be changed based on lyzedbytheobserver(option‘‘Load’’inFigure6).
observer’spreference.
| In order  | to make exporting | the adjacency   | matrices      |            |             |         |                   |     |
| --------- | ----------------- | --------------- | ------------- | ---------- | ----------- | ------- | ----------------- | --- |
|           |                   |                 |               | Computing  | the network | metrics | in Social Network |     |
| easier at | any time, the     | software allows | the adjacency |            |             |         |                   |     |
|           |                   |                 |               | Visualizer | software    |         |                   |     |
| matrix to | be saved as a TXT | file and then   | the user has  |            |             |         |                   |     |
two possibilities: (1) continue the observation without There are some freely available software packages on
removingthepreviousadjacencymatrix,thusmakingit the market to process the social network analysis. For
possible to sum all the matrices from the beginning or our specific case and following previous studies,32 we
(2) reset the system in order to build the adjacency chose the Social Network Visualizer (SocNetV; version
matrices from 0. It is also possible to import the adja- 1.5). This software is a graphical application for the
cency matrices’ files into any software for social analysisandvisualizationofsocialnetworks.33Itallows

| 164      |                       |     |     |     |     |     | ProcIMechEPartP:JSportsEngineeringandTechnology230(3) |     |     |     |     |     |
| -------- | --------------------- | --- | --- | --- | --- | --- | ----------------------------------------------------- | --- | --- | --- | --- | --- |
| Figure6. | PATO—usecasesdiagram. |     |     |     |     |     |                                                       |     |     |     |     |     |
the researcher to load formatted network data such as number of passes from player i to all the other team-
sociomatrices, to analyze the social and mathematical mates. The sum of all elements a (i6¼j) of the adja-
ij
properties of the corresponding social networks in the cency matrix, = Pn Pn a , is the first metric
|         |              |     |         |     |            |       |     |     | i=1 | j=1 ij |     |     |
| ------- | ------------ | --- | ------- | --- | ---------- | ----- | --- | --- | --- | ------ | --- | --- |
| form of | mathematical |     | graphs, | and | to compute | basic |     |     |     |        |     |     |
j6¼i
graphproperties,suchasdensity,diameterandcluster-
|     |     |     |     |     |     |     | used | in this | study, | namely, the | total links | (passes) |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------- | ------ | ----------- | ----------- | -------- |
ing coefficient, as well as more advanced structural between each team’s players. In the corresponding
| measures | such | as centrality | and | prestige | indices, | which |     |     |     |     |     |     |
| -------- | ---- | ------------- | --- | -------- | -------- | ----- | --- | --- | --- | --- | --- | --- |
graph,thisnumberisthetotallinesbetweenallplayers
| were used | in this | survey.33 | The | software | only | requires |     |     |     |     |     |     |
| --------- | ------- | --------- | --- | -------- | ---- | -------- | --- | --- | --- | --- | --- | --- |
(inourcasearcssincethegraphisdirected).
| the adjacency |         | matrix | to run. | Thus,    | PATO | software |       |          |         |           |          |             |
| ------------- | ------- | ------ | ------- | -------- | ---- | -------- | ----- | -------- | ------- | --------- | -------- | ----------- |
| complements   | SocNetV |        | for the | specific | case | of team  |       |          |         |           |          |             |
|               |         |        |         |          |      |          | Graph | density. | Because | a digraph | consists | of a finite |
sports.
numberofplayers(denotedbyn),inthecaseofordered
| For the | specific | case | of this | study | that | uses the |            |     |                    |               |     |              |
| ------- | -------- | ---- | ------- | ----- | ---- | -------- | ---------- | --- | ------------------ | ------------- | --- | ------------ |
|         |          |      |         |       |      |          | relations, |     | as in the teammate | interactions, |     | the possible |
weighteddirectedgraphstheory,twometricstocharac-
|            |         |            |     |               |        |       | directed | links | in a digraph | of n players | is n(n(cid:2)1); | the |
| ---------- | ------- | ---------- | --- | ------------- | ------ | ----- | -------- | ----- | ------------ | ------------ | ---------------- | --- |
| terize the | digraph | properties |     | were selected | (total | links |          |       |              |              |                  |     |
and density). For the case of centrality metrics, the densityiscomputedby
| degree prestige |     | and degree | centrality |     | were chosen. | The |     |     |     |     |     |     |
| --------------- | --- | ---------- | ---------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
L
| followinggivesabriefdescriptionofeachmetric. |     |     |     |     |     |     | D=  |     |     |     |     | ð1Þ |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n(n(cid:2)1)
Totallinks. Eachelementa oftheadjacencymatrixwas In both cases, the density is a ratio having a minimum
ij
the number of interactions (passes) from player i to of 0 (no lines/arcs present) and a maximum of 1 (all
player j and, in terms of the corresponding graph lines/arcsarepresent).
| (sociogram)                        | produced |              | by SocNetV, |      | it was represented |           |        |             |              |         |     |             |
| ---------------------------------- | -------- | ------------ | ----------- | ---- | ------------------ | --------- | ------ | ----------- | ------------ | ------- | --- | ----------- |
| byadirectedline(arc)betweenplayern |          |              |             |      | andplayern.        |           |        |             |              |         |     |             |
|                                    |          |              |             |      | i                  | j         | Degree | centrality. | A centrality | measure | for | a player in |
| The sum                            | of       | the elements | of          | each | row of             | the adja- |        |             |              |         |     |             |
thecontextofadigraphshouldbetheout-degreeofthe
Pn
| cency matrix |     |     | a ij ,j=1, | ...,n | was | the total |     |     |     |     |     |     |
| ------------ | --- | --- | ---------- | ----- | --- | --------- | --- | --- | --- | --- | --- | --- |
i=1 player, d o (n); i thus, it is possible to define C D (n) i as a
|     |     | j6¼i |     |     |     |     | player-leveldegreecentralityindexas34 |     |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | ------------------------------------- | --- | --- | --- | --- | --- |

| Clementeetal. |     |     |     |     |     |     |     |     |     |     |     |     |     | 165 |
| ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n
|         |      | X   |      |     |     |     | the same | room | (with | an individual |     | computer |     | with the |
| ------- | ---- | --- | ---- | --- | --- | --- | -------- | ---- | ----- | ------------- | --- | -------- | --- | -------- |
| C (n)=d | (n)= |     | x =x |     |     |     | ð2Þ      |      |       |               |     |          |     |          |
D i o i ij i+ video of match) and in the same day and time. Such
j=1
protocolallowedensuringthesameconditionstoevery
|     |     |     |     |     |     |     | coach. | Cohen’s | Kappa | test | was | used to | evaluate | the |
| --- | --- | --- | --- | --- | --- | --- | ------ | ------- | ----- | ---- | --- | ------- | -------- | --- |
Besidesthisalgorithm,anothercanbeusedasastan-
|     |     |     |     |     |     |     | intra- and | inter-reliability |     | of  | the data | collected |     | by coa- |
| --- | --- | --- | --- | --- | --- | --- | ---------- | ----------------- | --- | --- | -------- | --------- | --- | ------- |
dardmeasure ches. In the case of intra-reliability (the same coach
|     |     |     |     |     |     |     | measured | in two | occasions |     | with a | 10-day | interval), | the |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------ | --------- | --- | ------ | ------ | ---------- | --- |
d o (n) i
C0 (n)= ð3Þ Kappa value was 0.87. On the other hand, the inter-
| (D) | i (n(cid:2)1)2 |     |     |     |     |     |             |         |           |         |          |          |      |          |
| --- | -------------- | --- | --- | --- | --- | --- | ----------- | ------- | --------- | ------- | -------- | -------- | ---- | -------- |
|     |                |     |     |     |     |     | reliability | tested  | between   | coaches |          | revealed | a    | value of |
|     |                |     |     |     |     |     | 0.76. Both  | results | suggested |         | a strong | value    | that | con-     |
thatistheproportionofplayersthatareadjacentton. firms the reliability of the data collected by using
i
PATO.
| C0 (n) | is independent |     | of g and | thus | can be | compared |     |     |     |     |     |     |     |     |
| ------ | -------------- | --- | -------- | ---- | ------ | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
(D) i
acrossnetworksofdifferentsizes.34Inthisanalysis,the
players with a very high degree of centrality are called Comparison with other sports software
| hubs since | they | are | connected |     | to many |     | other |     |     |     |     |     |     |     |
| ---------- | ---- | --- | --------- | --- | ------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
neighbours.35 To test the accuracy, reliability and time consumption
|            |           |        |                 |          |          |       | of the            | software | to perform      |          | notational |                 | analysis | with  |
| ---------- | --------- | ------ | --------------- | -------- | -------- | ----- | ----------------- | -------- | --------------- | -------- | ---------- | --------------- | -------- | ----- |
|            |           |        |                 |          |          |       | other sports      |          | software,       | an       | r-Pearson  | correlation     |          | test  |
| Degree     | prestige. | The    | degree prestige |          | measures | the   | in-               |          |                 |          |            |                 |          |       |
|            |           |        |                 |          |          |       | wasperformed.     |          | Asinglematchwas |          |            | used            | for this | anal- |
| degree of  | each      | player | in a digraph    | context, |          | which | can               |          |                 |          |            |                 |          |       |
|            |           |        |                 |          |          |       | ysis. The         | same     | observer        | recorded |            | data            | in PATO  | and   |
| be denoted | by        | d (n). | The degree      | prestige | can      | be    | com-              |          |                 |          |            |                 |          |       |
|            |           | I j    |                 |          |          |       | in the LongoMatch |          | software.       |          | For        | the LongoMatch, |          | a     |
putedasfollows34
|             |         |      |     |     |     |     | specific   | PATO       | code was     | generated |               | to collect |            | the data |
| ----------- | ------- | ---- | --- | --- | --- | --- | ---------- | ---------- | ------------ | --------- | ------------- | ---------- | ---------- | -------- |
|             |         |      |     |     |     |     | in similar | conditions |              | to PATO.  |               | The        | results    | showed   |
| P D (n)=d i | I (n)=x | i +j |     |     |     |     | ð4Þ        |            |              |           |               |            |            |          |
|             |         |      |     |     |     |     | that to    | perform    | the analysis |           | in post-match |            | mode,      | the      |
|             |         |      |     |     |     |     | use of     | PATO       | consumed     | 94min     | and           | the        | LongoMatch |          |
Inordertostandardizethegroupsizeg,itispossible consumed 112min (19 more, 15% of the time). The r-
tocomputeasfollows Pearson correlation test to compare the sequence of
|     | x   |     |     |     |     |     | the units | of attack | (112 | in  | total) | showed | a   | positive, |
| --- | --- | --- | --- | --- | --- | --- | --------- | --------- | ---- | --- | ------ | ------ | --- | --------- |
| P0  | +   | j   |     |     |     |     |           |           |      |     |        |        |     |           |
(n )= ð5Þ nearly perfect value of 0.971. For that reason, the
| D i | n(cid:2) | 1   |     |     |     |     |                |     |             |     |          |     |          |     |
| --- | -------- | --- | --- | --- | --- | --- | -------------- | --- | ----------- | --- | -------- | --- | -------- | --- |
|     |          |     |     |     |     |     | inter-software |     | reliability | of  | the data | was | achieved | in  |
bothsystems.
| Betweenness | centrality. |     | Betweenness | centrality |     | measures |     |     |     |     |     |     |     |     |
| ----------- | ----------- | --- | ----------- | ---------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
theintermediateplayersbetweenneighbours.35
|     |          |         |       |        |     |       | Statistical | procedures |     |     |     |     |     |     |
| --- | -------- | ------- | ----- | ------ | --- | ----- | ----------- | ---------- | --- | --- | --- | --- | --- | --- |
|     |          |         | n,n,n | 2V(G), |     | g     |             |            |     |     |     |     |     |     |
| For | distinct | players | i j   | k      | let | ij be | the         |            |     |     |     |     |     |     |
total number of shortest paths between n and n and The influences of phase of competition (group matches
|     |     |     |     |     | i   |     | j   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
g (n ) be the number of shortest paths from n to n and elimination rounds) and positional roles (goal-
| ij k      |         |     |                |     |         | i      | j       |          |            |     |         |            |     |      |
| --------- | ------- | --- | -------------- | --- | ------- | ------ | ------- | -------- | ---------- | --- | ------- | ---------- | --- | ---- |
|           |         |     |                |     |         |        | keeper, | external | defenders, |     | central | defenders, |     | mid- |
| that pass | through | n k | . Furthermore, |     | for n k | 2V(G), | let     |          |            |     |         |            |     |      |
V(n) denote the set of all ordered pairs, (n,n) in fielders,externalmidfieldersandforwards)onthetotal
| i         |      |      |           |     |             | i   | j            |          |     |        |             |     |        |          |
| --------- | ---- | ---- | --------- | --- | ----------- | --- | ------------ | -------- | --- | ------ | ----------- | --- | ------ | -------- |
|           |      |      |           |     | distinct.35 |     | links, graph | density, |     | degree | centrality, |     | degree | prestige |
| V(G)3V(G) | such | that | i,j,k are | all |             | In  | that         |          |     |        |             |     |        |          |
sense,thebetweennesscentralityiscalculatedas and betweenness centrality were analyzed using two-
|      |     |     |        |     |     |     | way multivariate |     | analysis  |     | of variance     |     | (MANOVA) |         |
| ---- | --- | --- | ------ | --- | --- | --- | ---------------- | --- | --------- | --- | --------------- | --- | -------- | ------- |
|      |     | X   | g (n ) |     |     |     | after validating |     | normality |     | and homogeneity |     |          | assump- |
| C (n | )=  |     | ij k   |     |     |     | ð6Þ              |     |           |     |                 |     |          |         |
b k
|     |     |     | g ij |     |     |     | tions. MANOVA |     | was | specifically |     | chosen | because | it  |
| --- | --- | --- | ---- | --- | --- | --- | ------------- | --- | --- | ------------ | --- | ------ | ------- | --- |
(ni,nj)2V(nk)
|     |     |     |     |     |     |     | reduces | Type | I error | inflation | compared |     | with | analysis |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---- | ------- | --------- | -------- | --- | ---- | -------- |
(ANOVA).36
|        |      |             |           |     |                |     | of variance |     |        | Moreover,   |             | in  | many | cases, |
| ------ | ---- | ----------- | --------- | --- | -------------- | --- | ----------- | --- | ------ | ----------- | ----------- | --- | ---- | ------ |
| In the | case | of weighted | digraphs, |     | we standardize |     | it          |     |        |             |             |     |      |        |
|        |      |             |           |     |                |     | MANOVA      | can | detect | statistical | differences |     | that | many   |
justliketheotheractorcentralityindices34 one-way ANOVAs cannot.37 The assumption of nor-
|     |     |     |     |     |     |     | mality | for each | univariate |     | dependent |     | variable | was |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------- | ---------- | --- | --------- | --- | -------- | --- |
C (n )
C0(n )= b k ð7Þ examinedusingKolmogorov–Smirnovtests(p . 0.05).
b k
(n(cid:2)1)(n(cid:2)2)
|             |        |          |     |     |     |     | The assumption      |          | of the         | homogeneity |     | of          | each        | group’s  |
| ----------- | ------ | -------- | --- | --- | --- | --- | ------------------- | -------- | -------------- | ----------- | --- | ----------- | ----------- | -------- |
|             |        |          |     |     |     |     | variance/covariance |          | matrix         |             | was | examined    |             | with the |
|             |        |          |     |     |     |     | Box’s M             | test.    | No homogeneity |             | was | shown.      | When        | the      |
| Reliability | of the | software |     |     |     |     |                     |          |                |             |     |             |             |          |
|             |        |          |     |     |     |     | MANOVA              | detected |                | significant |     | statistical | differences |          |
In order to ensure the reliability of the data collecting between the two factors, we proceeded to the two-way
process, a small case study was conducted with 10 ANOVA for each dependent variable, followed by
expert soccer coaches (more than 5 years of experience Tukey’s honest significant difference (HSD) post hoc
in elite soccer) using a test–retest protocol with a 10- test.36 When the two-way ANOVA showed an interac-
day interval protocol. Each coach used the PATO to tion between factors, it also generated a new variable
performtheobservation,andthevideowasobservedin thatcrossedthetwofactors(example:groupmatches3

| 166 |     |     |     | ProcIMechEPartP:JSportsEngineeringandTechnology230(3) |     |     |     |     |     |     |
| --- | --- | --- | --- | ----------------------------------------------------- | --- | --- | --- | --- | --- | --- |
goalkeeper)foreachdependentvariabletoidentifysta- is described as follows. The two-way MANOVA
tistical significance.38 Ultimately, the statistical proce- revealed that the strategic position (g=1:347;
dures used were one-way ANOVA and Tukey’s HSD F=10.599; p=0.001; h2=0:449; moderate effect
p
post hoc. If no interactions were detected in two-way size) hadsignificant main effects on thecentralitymea-
ANOVA, a one-way ANOVA was used for each inde- sures.Nostatisticaldifferenceswerefoundinthephase
pendent variable. The following scale was used to of competition (g=0:004; F=0.087; p=0.967;
| classify | the effect size (partial | h2) of the test:39 | small, | h2=0:004; |      |       |               |     |             |        |
| -------- | ------------------------ | ------------------ | ------ | --------- | ---- | ----- | ------------- | --- | ----------- | ------ |
|          |                          |                    |        |           | very | small | effect size). | No  | significant | inter- |
p
0.14–0.36; moderate, 0.37–0.50 and large, 0.51–1. All action (g=0:284; F=1.362; p=0.169; h2=0:0952;
p
statistical analyses were performed using IBM SPSS verysmalleffectsize)wasfoundbetweenphaseofcom-
Statistics(version22)atasignificancelevelofp \ 0.05. petition and strategic position on centrality measures.
|     |     |     |     | Therefore,  | one-way  | ANOVA   |     | was performed |     | on each |
| --- | --- | --- | --- | ----------- | -------- | ------- | --- | ------------- | --- | ------- |
|     |     |     |     | independent | variable | because | no  | interaction   | was | found   |
Results
amongfactors.
The network metrics based on graph and digraph the- Nostatisticaldifferencesinthephaseofcompetition
ory allowed obtaining the values of specific kind of (Table 1) were observed in %DPrestige (F=0.161;
|              |                    |             |           | p=0.690; | h2=0:002; |     | very | small | effect | size), |
| ------------ | ------------------ | ----------- | --------- | -------- | --------- | --- | ---- | ----- | ------ | ------ |
| interactions | between teammates. | This is the | main core |          | p         |     |      |       |        |        |
of network. Nevertheless, and in order to improve the %DCentrality (F=0.197; p=0.658; h2=0:003; very
p
|           |                    |                   |       | small effect | size) | and | %BetweennessC |     | (F=0.2067; |     |
| --------- | ------------------ | ----------------- | ----- | ------------ | ----- | --- | ------------- | --- | ---------- | --- |
| knowledge | about the variance | between different | vari- |              |       |     |               |     |            |     |
p=0.652;h2=0:003;verysmalleffectsize).
| ables, aninferentialstatistical |     | analysiswasmadeandit |     |     |     |     |     |     |     |     |
| ------------------------------- | --- | -------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
p
Table1. One-wayANOVAvaluesinphaseofcompetitionin%DPrestigeand%DCentrality.
|     |     |     |     | Mean(SD) |     | F   |     | p   |     | h2  |
| --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- |
p
%DPrestige
| Groupmatches       |     | Goalkeeper          |     | 2.86(0.39)  |     | 0.161 |     | 0.690 |     | 0.002 |
| ------------------ | --- | ------------------- | --- | ----------- | --- | ----- | --- | ----- | --- | ----- |
|                    |     | Externaldefenders   |     | 7.99(1.59)  |     |       |     |       |     |       |
|                    |     | Centraldefenders    |     | 9.89(3.35)  |     |       |     |       |     |       |
|                    |     | Centralmidfielders  |     | 13.51(2.41) |     |       |     |       |     |       |
|                    |     | Externalmidfielders |     | 7.75(1.11)  |     |       |     |       |     |       |
|                    |     | Forwards            |     | 5.32(1.42)  |     |       |     |       |     |       |
| Eliminationmatches |     | Goalkeeper          |     | 3.88(1.54)  |     |       |     |       |     |       |
|                    |     | Externaldefenders   |     | 7.62(3.56)  |     |       |     |       |     |       |
|                    |     | Centraldefenders    |     | 9.47(1.81)  |     |       |     |       |     |       |
|                    |     | CentralMidfielders  |     | 12.32(2.09) |     |       |     |       |     |       |
|                    |     | Externalmidfielders |     | 9.62(1.54)  |     |       |     |       |     |       |
|                    |     | Forwards            |     | 5.75(1.88)  |     |       |     |       |     |       |
%DCentrality
| Groupmatches       |     | Goalkeeper          |     | 4.95(0.35)  |     | 0.197 |     | 0.658 |     | 0.003 |
| ------------------ | --- | ------------------- | --- | ----------- | --- | ----- | --- | ----- | --- | ----- |
|                    |     | Externaldefenders   |     | 7.98(1.25)  |     |       |     |       |     |       |
|                    |     | Centraldefenders    |     | 11.25(3.83) |     |       |     |       |     |       |
|                    |     | Centralmidfielders  |     | 13.65(2.75) |     |       |     |       |     |       |
|                    |     | Externalmidfielders |     | 6.03(0.48)  |     |       |     |       |     |       |
|                    |     | Forwards            |     | 3.60(0.72)  |     |       |     |       |     |       |
| Eliminationmatches |     | Goalkeeper          |     | 6.01(1.68)  |     |       |     |       |     |       |
|                    |     | Externaldefenders   |     | 9.62(3.29)  |     |       |     |       |     |       |
|                    |     | Centraldefenders    |     | 10.71(2.12) |     |       |     |       |     |       |
|                    |     | Centralmidfielders  |     | 11.79(2.83) |     |       |     |       |     |       |
|                    |     | Externalmidfielders |     | 7.05(1.66)  |     |       |     |       |     |       |
|                    |     | Forwards            |     | 3.89(1.36)  |     |       |     |       |     |       |
%BetweennessC
| Groupmatches       |     | Goalkeeper          |     | 1.46(0.81)  |     | 0.206 |     | 0.652 |     | 0.003 |
| ------------------ | --- | ------------------- | --- | ----------- | --- | ----- | --- | ----- | --- | ----- |
|                    |     | Externaldefenders   |     | 7.72(5.35)  |     |       |     |       |     |       |
|                    |     | Centraldefenders    |     | 10.86(5.04) |     |       |     |       |     |       |
|                    |     | Centralmidfielders  |     | 15.86(7.08) |     |       |     |       |     |       |
|                    |     | Externalmidfielders |     | 4.75(1.88)  |     |       |     |       |     |       |
|                    |     | Forwards            |     | 4.31(1.96)  |     |       |     |       |     |       |
| Eliminationmatches |     | Goalkeeper          |     | 3.48(1.46)  |     |       |     |       |     |       |
|                    |     | Externaldefenders   |     | 10.03(5.63) |     |       |     |       |     |       |
|                    |     | Centraldefenders    |     | 11.12(3.23) |     |       |     |       |     |       |
|                    |     | Centralmidfielders  |     | 11.74(4.43) |     |       |     |       |     |       |
|                    |     | Externalmidfielders |     | 7.42(2.74)  |     |       |     |       |     |       |
|                    |     | Forwards            |     | 4.19(2.09)  |     |       |     |       |     |       |
%DPrestige:%degreeprestige;SD:standarddeviation;%DCentrality:%degreecentrality;%BetweennessC:%betweennesscentrality.

| Clementeetal. |     |     |     |     |     |     |     |     |     |     |     |     |     | 167 |
| ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Table2. One-wayANOVAvaluesinstrategicpositionin%DPrestigeand%DCentrality.
|     |     | GK  |     |     | ED  | CD  |     | MF  |     |     | EMF |     | FW  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
%DPrestige 3.45(1.24)a,b,c,d 7.78(2.80)c,e 9.65(2.47)c,e,f 12.83(2.26)b,c,d,e,f 8.82(1.64)c,e,f 5.57(3.58)b,c,d
%DCentrality 5.55(1.33)b,c 8.91(2.67)c,f 10.94(2.85)d,e,f 12.58(2.89)a,d,e,f 6.61(1.36)b,c 3.76(1.06)a,b,c
%BetweennessC 2.61(1.56)a,b,c 9.03(5.43)c,e 11.01(3.93)e,f 13.50(5.94)a,d,e,f 6.28(2.70)c 4.24(1.86)b,c
GK:goalkeeper;ED:externaldefender;CD:centraldefender;MF:midfielder;EMF:externalmidfielder;FW:forward;%DPrestige:%degree
prestige;%DCentrality:%degreecentrality;%BetweennessC:%betweennesscentrality.
Significantlydifferentcomparedwithaexternaldefenders,bcentraldefenders,ccentralmidfielders,dexternalmidfielders,egoalkeeperandfforwardsat
p\0.05.
Table3. One-wayANOVAvaluesinphaseofcompetitionin thus increasing the intervention of midfielders that
totallinksandgraphdensity.
|     |     |              |     |     |                    |     | links    | the      | defenders | and       | forwards. | On              | the other | hand, |
| --- | --- | ------------ | --- | --- | ------------------ | --- | -------- | -------- | --------- | --------- | --------- | --------------- | --------- | ----- |
|     |     |              |     |     |                    |     | the      | smallest | values,   | excluding |           | the goalkeeper, |           | were  |
|     |     | Groupmatches |     |     | Eliminationmatches |     |          |          |           |           |           |                 |           |       |
|     |     |              |     |     |                    |     | achieved | by       | the       | German    | forwards. | Once            | again,    | these |
Totallinks 88.00(1.00) 90.25(3.77) values can be justified by the style of play of Germany
| Graphdensity |     | 0.80(0.01) |     |     | 0.82(0.03) |     |       |      |                 |                  |         |              |       |           |
| ------------ | --- | ---------- | --- | --- | ---------- | --- | ----- | ---- | --------------- | ---------------- | ------- | ------------ | ----- | --------- |
|              |     |            |     |     |            |     | that  | does | not exclusively |                  | depend  | on forwards  |       | to con-   |
|              |     |            |     |     |            |     | clude | the  | attacks.        | Similar          | results | were         | found | in previ- |
|              |     |            |     |     |            |     | ous   | FIFA | World           | Cup tournaments, |         | particularly |       | in the    |
Spanishteam.22,25
| Statistical | differences   |       | in     | the strategic | position     | were     |          |          |         |         |             |               |         |          |
| ----------- | ------------- | ----- | ------ | ------------- | ------------ | -------- | -------- | -------- | ------- | ------- | ----------- | ------------- | ------- | -------- |
|             |               |       |        |               |              |          | In       | the      | case of | degree  | centrality  | (out-degree), |         | it was   |
| found       | in %DPrestige |       |        | (F=26.083;    |              | p=0.001; |          |          |         |         |             |               |         |          |
|             |               |       |        |               |              |          | possible | to       | observe | that    | midfielders | and           | central | defen-   |
| h2=0:667;   |               | large | effect | size),        | %DCentrality |          |          |          |         |         |             |               |         |          |
| p           |               |       |        |               |              |          | ders     | achieved | the     | biggest | values.     | These         | values  | are also |
h2
| (F=24.243;        | p=0.001; |     |     | =0:651;    | large | effect size) |          |      |            | studies.25,27 |     |         |         |            |
| ----------------- | -------- | --- | --- | ---------- | ----- | ------------ | -------- | ---- | ---------- | ------------- | --- | ------- | ------- | ---------- |
|                   |          |     | p   |            |       |              | in line  | with | previous   |               |     | The     | degree  | centrality |
| and %BetweennessC |          |     |     | (F=11.058; |       | p=0.001;     |          |      |            |               |     |         |         |            |
|                   |          |     |     |            |       |              | measures |      | the levels | of passes     |     | made by | players | to their   |
h2=0:460;
moderate effect size). The post hoc values teammates. In this case, the central defenders followed
p
canbefoundinTable2.
|     |     |     |     |     |     |     | the | midfielders | in  | the greatest |     | number | of passes | made |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ------------ | --- | ------ | --------- | ---- |
Nostatisticaldifferencesinthephaseofcompetition
|            |       |        |       |           |         |           | by teammates, |          | thus   | suggesting  |          | a pattern     | based | on ball  |
| ---------- | ----- | ------ | ----- | --------- | ------- | --------- | ------------- | -------- | ------ | ----------- | -------- | ------------- | ----- | -------- |
| were found | in    | total  | links | (F=0.970; |         | p=0.370;  |               |          |        |             |          |               |       |          |
|            |       |        |       |           |         |           | circulation   |          | by the | center.     | In other | studies,      | the   | greatest |
| h2=0:162;  | small | effect | size) | and       | density | (F=0.970; |               |          |        |             |          |               |       |          |
| p          |       |        |       |           |         |           | values        | followed | by     | midfielders |          | were achieved |       | by wide  |
h2=0:162;
| p=0.370; |     |     | small | effect | size). The | descrip- |           |     |       |        |          |       |         |        |
| -------- | --- | --- | ----- | ------ | ---------- | -------- | --------- | --- | ----- | ------ | -------- | ----- | ------- | ------ |
|          | p   |     |       |        |            |          | defenders |     | based | on the | specific | style | of play | of the |
tivestatisticscanbefoundinTable3.
teamstobuildtheattacksfromthewings.28
|     |     |     |     |     |     |     | It       | was    | also found | in  | this | study that | the         | German |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------ | ---------- | --- | ---- | ---------- | ----------- | ------ |
|     |     |     |     |     |     |     | national | soccer | team       | did | not  | change the | recruitment | of     |
Discussion
|     |     |     |     |     |     |     | other | positional | roles | between |     | the group | matches | and |
| --- | --- | --- | --- | --- | --- | --- | ----- | ---------- | ----- | ------- | --- | --------- | ------- | --- |
cases,40
This study had two aims. The first was to introduce elimination matches. In some after scoring, the
new software to process the match analysis based on a teams in elimination matches increase their defensive
network approach. The secondwas toprocess thedata behavior andchangethe styleofplayfor amoredirect
extracted from the software and to compute the net- onetoexploitthecounter-attack.Suchapatterncanbe
representedinthedirectionofpassesbygreatestvalues
| work metrics | in  | a specific |     | case study | of the | German |     |     |     |     |     |     |     |     |
| ------------ | --- | ---------- | --- | ---------- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
national soccer team in the FIFA World Cup 2014. achievedbyforwardsin-degreeprestige.IntheGerman
|             |     |              |     |            |               |     | national | soccer | team, |     | such changes |     | did not | happen, |
| ----------- | --- | ------------ | --- | ---------- | ------------- | --- | -------- | ------ | ----- | --- | ------------ | --- | ------- | ------- |
| Two metrics | to  | characterize |     | thedigraph | propertiesand |     |          |        |       |     |              |     |         |         |
two metrics to identify the centrality levels of players suggesting that the team maintained a consistent style
| wereused. |     |     |     |     |     |     | ofplayofbuildingattackinalltypesofcompetition. |     |     |     |     |     |     |     |
| --------- | --- | --- | --- | --- | --- | --- | ---------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
In this study, it was possible to observe that the In the case of digraph properties, the values did not
degree prestige and degree centrality revealed the pro- statistically change between the group matches and the
eliminationmatches.Fromthehighestvaluesofdensity
| minent players |     | in building | attacks. |     | Midfielders | had the |     |     |     |     |     |     |     |     |
| -------------- | --- | ----------- | -------- | --- | ----------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
biggest values of degree prestige (in-degree), thus sug- and total links, it was also found in this study that the
|         |            |         |     |         |                |     | German |     | national | soccer | team | did | not change | the |
| ------- | ---------- | ------- | --- | ------- | -------------- | --- | ------ | --- | -------- | ------ | ---- | --- | ---------- | --- |
| gesting | that these | players |     | are the | most recruited | by  |        |     |          |        |      |     |            |     |
teammates to circulate the ball and attack. These find- recruitmentofotherpositionalrolesbetweenthegroup
ings are in line with previous studies that analyzed all matches andeliminationmatches. Insomecases,2 after
attack.25,28
units of In particular, cases of analysis scoring,theteamsineliminationmatchesincreasetheir
centered on quickly attacking transitions or counter- defensive behavior and change the style of play for a
|          |          |          |     |         |         |           | more | direct | one | to exploit | the | counter-attack. |     | Such a |
| -------- | -------- | -------- | --- | ------- | ------- | --------- | ---- | ------ | --- | ---------- | --- | --------------- | --- | ------ |
| attacks; | the most | involved |     | players | are the | wide mid- |      |        |     |            |     |                 |     |        |
fielders or the forwards.32 Nevertheless, the German pattern can be represented in the digraph by greatest
|     |     |     |     |     |     |     | values | achieved | by  | forwards |     | in-degree | prestige. | In the |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------- | --- | -------- | --- | --------- | --------- | ------ |
nationalsoccerteamduringtheFIFAWorldCup2014
showed a pattern of attack based on ball circulation, German national soccer team, such changes did not

| 168 |     |     |     |     |     |     | ProcIMechEPartP:JSportsEngineeringandTechnology230(3) |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------------------------------------------- | --- | --- | --- | --- | --- |
happen, suggesting that the team maintained a consis- making it possible to increase the strategic and tactical
tent style of play of positional attack in all types of informationforcoachesandtheirstaff.
| competition, | proof | that | the | style of | play | is based | on  |     |     |     |     |     |
| ------------ | ----- | ---- | --- | -------- | ---- | -------- | --- | --- | --- | --- | --- | --- |
positionalattackandnotincounter-attack.Inthecases Practical application and future
ofteamsthatuseamoredirectstyleofplay,thedensity
Inthefuture,thesoftwarewillprovideupdatesthrough
| is smallest.27 |     | The greatest |     | values | achieved | by  | the |     |     |     |     |     |
| -------------- | --- | ------------ | --- | ------ | -------- | --- | --- | --- | --- | --- | --- | --- |
German national soccer team in this case of digraph asimplevisualizationofnetworksbasedonthelevelof
interactionsandinter-dependency.Forthatreason,the
| properties | are      | also in | line   | with       | the literature |              | that      |           |           |           |       |          |
| ---------- | -------- | ------- | ------ | ---------- | -------------- | ------------ | --------- | --------- | --------- | --------- | ----- | -------- |
|            |          |         |        |            |                |              | edges and | the nodes | will have | different | sizes | based on |
| revealed   | that the | biggest | values | of density |                | and smallest |           |           |           |           |       |          |
valuesofheterogeneityledtothebestperformance.23 the weight of interactions. If each coach chooses only
|     |            |        |         |          |     |             | one player, | the connections |     | of that | player | will only |
| --- | ---------- | ------ | ------- | -------- | --- | ----------- | ----------- | --------------- | --- | ------- | ------ | --------- |
| The | usefulness | of the | network | approach |     | to identify |             |                 |     |         |        |           |
the prominent players and to identify the interaction appear between the teammates that cooperated with
|            |     |           |     |             |           |     | him. Moreover, | the            | PATO  | will make | it  | possible to |
| ---------- | --- | --------- | --- | ----------- | --------- | --- | -------------- | -------------- | ----- | --------- | --- | ----------- |
| properties | of  | teammates | is  | undeniable. | Moreover, |     | it is          |                |       |           |     |             |
|            |     |           |     |             |           |     | observe        | the dependency | level | between   | the | teammates   |
importanttoconsiderthatindividualandgeneralprop-
|           |         |     |              |     |          |             | and the | players that received |     | more connections |     | to him. |
| --------- | ------- | --- | ------------ | --- | -------- | ----------- | ------- | --------------------- | --- | ---------------- | --- | ------- |
| erties of | network | can | be analyzed, |     | allowing | to identify |         |                       |     |                  |     |         |
Duringthiscentralizationanalysis,itwillalsobepossi-
| some patterns |     | of interactions |     | and then | contribute |     | for a |     |     |     |     |     |
| ------------- | --- | --------------- | --- | -------- | ---------- | --- | ----- | --- | --- | --- | --- | --- |
betterunderstanding of theteam’sdynamic. Thus, net- ble to identify the sub-groups inside a team to predict
themostcommonpassingsequencesinagivencontext.
workapproachismuchmorethanonlytostudypasses.
The software may be used toidentify howthemarking Theuserwillhavethepossibilitytoidentifythespecific
|              |             |     |                |     |           |         | moments        | (e.g. building | attack       | with | ball      | circulation, |
| ------------ | ----------- | --- | -------------- | --- | --------- | ------- | -------------- | -------------- | ------------ | ---- | --------- | ------------ |
| relationship | between     |     | defenders      | and | attackers | happens |                |                |              |      |           |              |
|              |             |     |                |     |           |         | counter-attack | or quick       | transition), |      | and based | on such      |
| or even      | to identify |     | the positional |     | switching | among   |                |                |              |      |           |              |
teammates. Nevertheless, until now there was no spe- organization, the more frequent passing sequences per
|                |     |              |     |         |          |     | each type | of attack will | appear. | This | identification | will |
| -------------- | --- | ------------ | --- | ------- | -------- | --- | --------- | -------------- | ------- | ---- | -------------- | ---- |
| cific software |     | for applying |     | such an | approach | in  | team      |                |         |      |                |      |
sports. With the PATO software, it is possible to help to characterize the style of play and provide such
informationtoavoidorexploittheevidence.
| quickly | codify | the interactions |     | and | immediately | extract |     |     |     |     |     |     |
| ------- | ------ | ---------------- | --- | --- | ----------- | ------- | --- | --- | --- | --- | --- | --- |
theadjacencymatricestoimportintoregularsocialnet-
| work analysis |     | software. | This | advantage |     | reduces | the |     |     |     |     |     |
| ------------- | --- | --------- | ---- | --------- | --- | ------- | --- | --- | --- | --- | --- | --- |
Conclusion
| time spent | on  | a paper-and-pencil |     |     | approach | or  | even |     |     |     |     |     |
| ---------- | --- | ------------------ | --- | --- | -------- | --- | ---- | --- | --- | --- | --- | --- |
Excel solutions. Moreover, by combining the PATO This study introduced the PATO and its compatibility
software with SocNetV, it is very user-friendly to pro- with SocNetV. The PATO software allows the user to
cess all the data and extract the main properties of the quickly codify the interactions between teammates and
team’sdigraphandthecentralityandprominencelevels immediately export the data as adjacency matrices to
ofteamplayers. be imported into SocNetV or similar. The network
Nevertheless, a major concern is the way in which approach enabled the identification of the prominent
coaches may receive the feedback. The software is a players in the German national soccer team during the
user-friendlysolutiontodatacollection. Althoughthey FIFA World Cup 2014. Using these data, it was possi-
are utility, it is important to add new functions to pro- ble to characterize that the German national soccer
ducesmallreportsaboutthestatisticaldataandtocon- team based their attacking process on building (posi-
vert such reports into data interpretation in order to tional attack) and not on counter-attack. Midfielders
increasethecoaches’perceptionabouttheanalysisthat had the biggest values of degree prestige and degree
was made. Such solution will be integrated in next centrality, followed by central defenders, revealing the
advancesofthesoftwaretocollectthefeedbackofcoa-
|     |     |     |     |     |     |     | tendency | to build the | attack | using | small | passes and |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------ | ------ | ----- | ----- | ---------- |
chesabouttheapplicabilityofthesoftware. linking all the sectors. The digraph properties showed
This study had as major limitations the non- great values of density and total links, revealing the
comparison of software with other similar software. capacityoftheGermannationalsoccerteamtoinvolve
Nevertheless,thesimilararetooexpensiveandnotgen- alltheplayersduringtheattackingprocess.
| eralizable | to the | team | sports | community. | Another |     | lim- |     |     |     |     |     |
| ---------- | ------ | ---- | ------ | ---------- | ------- | --- | ---- | --- | --- | --- | --- | --- |
itation of our study was the use of a simple case study Declarationofconflictinginterests
| with only | one | team. Nevertheless, |     | the | main | aim was | to          |          |              |     |           |             |
| --------- | --- | ------------------- | --- | --- | ---- | ------- | ----------- | -------- | ------------ | --- | --------- | ----------- |
|           |     |                     |     |     |      |         | The authors | declared | no potential |     | conflicts | of interest |
introduce the software and its applicability for team withrespecttotheresearch,authorshipand/orpublica-
| sports analysis. |     | As a | user-friendly |     | tool, the | next | step |     |     |     |     |     |
| ---------------- | --- | ---- | ------------- | --- | --------- | ---- | ---- | --- | --- | --- | --- | --- |
tionofthisarticle.
| will be | to convert | the          | computer | software |     | for smart- |     |     |     |     |     |     |
| ------- | ---------- | ------------ | -------- | -------- | --- | ---------- | --- | --- | --- | --- | --- | --- |
| phones  | and tablet | applications |          | in order | to  | extend     | the |     |     |     |     |     |
Funding
| possibilities | to  | the whole |     | team | sports | community. |     |     |     |     |     |     |
| ------------- | --- | --------- | --- | ---- | ------ | ---------- | --- | --- | --- | --- | --- | --- |
Using the network approach, it will be possible to The author(s) disclosed receipt of the following finan-
extract the patterns of interactions among teammates cial support for the research, authorship, and/or publi-
and to identify the specific styles of play of teams. It cation of this article: This study was carried out in the
will also be possible to identify the prominent players scope of R&D Unit 50008, financed by UID/EEA/
| and their | influence | during |     | the collective |     | organization | 50008/2013. |     |     |     |     |     |
| --------- | --------- | ------ | --- | -------------- | --- | ------------ | ----------- | --- | --- | --- | --- | --- |

Clementeetal. 169
References 18. Clemente FM, Couceiro MS, Martins FML, et al. An
online tactical metrics applied to football game. Res J
1. Gre´haigne JF, Bouthier D and David B. Dynamic-sys-
ApplSciEngTech2013;5(5):1700–1719.
tem analysis of opponent relationship in collective
19. ClementeFM,MartinsFML,CouceiroMS,etal.Devel-
actionsinfootball.JSportSci1997;15(2):137–149.
oping a football tactical metric to estimate the sectorial
2. CarlingC,WilliamsAMandReillyT.Handbookofsoc-
lines: a case study. In: Murgante B, Misra S, Rocha
cer match analysis: a systematic approach to improving
AMAC,etal.(eds)Computationalscienceanditsapplica-
performance. London and New York: Taylor & Francis
tions.Berlin:Springer,2014,pp.743–753.
Group,2005.
20. ClementeFM,CouceiroMS,MartinsFML,etal.Soccer
3. Sarmento H, Marcelino R, Anguera MT, et al. Match
team’s tactical behaviour: measuring territorial domain.
analysis in football: a systematic review. J Sport Sci
ProcIMechE,PartP:JSportsEngineeringandTechnol-
2014;32(20):1831–1843.
ogy2015;229(1):58–66.
4. ClementeFM,CouceiroMS,MartinsFML,etal.Practi-
21. Clemente FM, Martins FML, Couceiro MS, et al.
cal implementation of computational tactical metrics for
Inspectingteammates’coverageduringattackingplaysin
the football game: towards an augmenting perception of
a football game: a case study. Int J Perform Anal Sport
coaches and sport analysts. In: Murgante B, Misra S,
2014;14(2):1–27.
Rocha AMAC,et al.(eds) Computational science andits
22. Duch J, Waitzman JS and Amaral LA. Quantifying the
applications.Berlin:Springer,2014,pp.712–727.
performance of individual players in a team activity.
5. FranksIMandMcGarryT.Thescienceofmatchanaly-
PLoSONE2010;5(6):e10937.
sis. In: Reilly T (ed.) Science and football. Oxon: Spon
23. Grund TU. Network structure and team performance:
Press,Taylor&FrancisGroup,1996,pp.363–375.
thecaseofEnglishPremierLeaguesoccerteams.SocNet-
6. BarreiraD,GargantaJ,Guimara˜esP,etal.Ballrecovery
works2012;34(4):682–690.
patterns as a performance indicator in elite soccer. Proc
24. BourboussonJ,PoizatG,SauryJ,etal.Teamcoordina-
IMechE, Part P: J Sports Engineering and Technology
tion in basketball: description of the cognitive connec-
2014;228(1):61–72.
tions among teammates. J Appl Sport Psychol 2010;
7. CostaIT,GargantaJ,Greco PJ,etal.Influence ofrela-
22(2):150–166.
tive age effects and quality of tactical behaviour in the
25. Pen˜aJLand TouchetteH.Anetworktheoryanalysisof
performance of youth football players. Int J Perform
footballstrategies,http://arxiv.org/abs/1206.6904
AnalSport2010;10(2):82–97.
26. CottaC,MoraAM,MereloJJ,etal.Anetworkanalysis
8. Lago-Pen˜asCandDellalA.Ballpossessionstrategiesin
ofthe2010FIFAworldcupchampionteamplay.JSyst
elite soccer according to the evolution of the match-
SciComplex2013;26(1):21–42.
score:theinfluenceofsituationalvariables.JHumKinet
27. ClementeFM,MartinsFML,CouceiroMS,etal.Anet-
2010;25:93–100.
work approach to characterize the teammates’ interac-
9. ClementeFM,CouceiroMS,FernandoML,etal. Mea-
tionsonfootball:asinglematchanalysis.CuadPsicoldel
suring tactical behaviour using technological metrics:
Deport2014;14(3):141–148.
case study of a football game. Int J Sport Sci Coach
28. ClementeFM,CouceiroMS,MartinsFML,etal.Using
2013;8(4):723–739.
networkmetricstoinvestigatefootballteamplayers’con-
10. Carling C, Bloomfield J, Nelsen L, et al. The role of
nections:apilotstudy.Motriz2014;20(3):262–271.
motion analysis in elite soccer. Sport Med 2008; 38(10):
29. PassosP,DavidsK,Arau´joD,etal.Networksasanovel
839–862.
tool for studying team ball sports as complex social sys-
11. Costa IT, Garganta J, Greco PJ, et al. Sistema de ava-
tems.JSciMedSport2011;14(2):170–176.
liaxca˜ota´cticanoFutebol(FUT-SAT):desenvolvimentoe
30. Duarte R, Arau´jo D, Correia V, et al. Sports teams as
validaxca˜opreliminar.Motricidade2011;7(1):69–84.
superorganisms: implications of sociobiological models
12. BarreiraD,GargantaJ,CastellanoJ,etal.SoccerEye:a
ofbehaviourforresearchandpracticeinteamsportsper-
software solution to observe and record behaviours in
formanceanalysis.SportsMed2012;42(8):633–642.
sportsettings.OpenSportsSciJ2013;6:47–55.
31. Robinson GandO’DonoghueP.A weightedkappasta-
13. Rampinini E, Alberti G, Fiorenza M, et al. Accuracy of
tistic for reliability testing in performance analysis of
GPS devices for measuring high-intensity running in
sport.IntJPerformAnalSport2007;7(1):12–19.
field-based team sports. Int J Sports Med 2015; 36: 49–
32. Malta P and Travassos B. Characterization of the
53.
defense-attack transition of a soccer team. Motricidade
14. Frencken WGP, Lemmink KAPM and Delleman NJ.
2014;10(1):27–37.
Soccer-specificaccuracyandvalidityofthelocalposition
33. Kalamaras D. Social Networks Visualizer (SocNetV):
measurement(LPM)system.JSciMedSport2010;13(6):
social network analysis and visualization software. Social
641–645.
NetworksVisualizer,2014,http://socnetv.sourceforge.net
15. CouceiroMS,ClementeFMandMartinsFML.Analysis
34. WassermanSandFaustK.Socialnetworkanalysis:meth-
offootballplayer’smotioninviewoffractionalcalculus.
ods and applications. New York: Cambridge University
CentEurJPhys2013;11(6):714–723.
Press,1994.
16. Travassos B, Davids K, Arau´jo D, et al. Performance
35. Pavlopoulos GA, Secrier M, Moschopoulos CN, et al.
analysis in team sports: advances from an Ecological
Using graph theory to analyze biological networks. Bio-
Dynamics approach. Int J Perform Anal Sport 2013;
DataMin2011;4(1):10.
13(1):83–95.
36. O’Donoghue P. Statistics for sport and exercise studies.
17. ClementeFM,CouceiroMS,MartinsFML,etal.Intelli-
Anintroduction.LondonandNewYork:Routledge,Tay-
gent systems for analyzing soccer games: the weighted
lor&FrancisGroup,2012.
centroid.IngInvestig2014;34(3):70–75.

170 ProcIMechEPartP:JSportsEngineeringandTechnology230(3)
37. Pallant J. SPSS survival manual: a step by step guide to 39. PierceCA,BlockRAandAguinisH.Cautionarynoteon
dataanalysisusingtheSPSSprogram.CrowsNest,NSW, reporting Eta-squared values from multifactor ANOVA
Australia:Allen&Unwin,2011. designs.EducPsycholMeas2004;64(6):916–924.
38. Maroco J. Ana´lise Estatı´stica com utilizaxca˜o do SPSS 40. Gre´haigneJF.L’organisationdujeuenfootball.Joinville-
[Statistical analysis with SPSS]. Lisbon: Edixco˜es Silabo, le-Pont:E´ditionsActio,1992.
2012.