Journal of Sports Sciences

ISSN: 0264-0414 (Print) 1466-447X (Online) Journal homepage: www.tandfonline.com/journals/rjsp20

Network-based centrality measures and physical
demands in football regarding player position: Is
there a connection? A preliminary study

J. Castellano & I. Echeazarra

To cite this article: J. Castellano & I. Echeazarra (2019) Network-based centrality measures and
physical demands in football regarding player position: Is there a connection? A preliminary
study, Journal of Sports Sciences, 37:23, 2631-2638, DOI: 10.1080/02640414.2019.1589919

To link to this article:  https://doi.org/10.1080/02640414.2019.1589919

Published online: 20 Mar 2019.

Submit your article to this journal

Article views: 1748

View related articles

View Crossmark data

Citing articles: 15 View citing articles

Full Terms & Conditions of access and use can be found at
https://www.tandfonline.com/action/journalInformation?journalCode=rjsp20

JOURNAL OF SPORTS SCIENCES
2019, VOL. 37, NO. 23, 2631–2638
https://doi.org/10.1080/02640414.2019.1589919

SPORTS PERFORMANCE

Network-based centrality measures and physical demands in football regarding
player position: Is there a connection? A preliminary study

J. Castellano and I. Echeazarra

Faculty of Education and Sport, University of the Basque Country (UPV/EHU), Vitoria-Gasteiz, Spain

ABSTRACT
This study’s main objective is to analyse the relationship between network-based centrality mea-
sures and physical demands in elite football players. Thirty-six matches from La Liga, the Spanish
league, were analysed in the 2017/18 season. The analysis of networks formed by team players
passing the ball included: degree-prestige (DP), degree-centrality (DC), betweenness-centrality (BC),
page-rank (PRP) and closeness-centrality (IRCC). A video-based system was used for analysing total
distance (TDpos) and distance run >21Km/h (TD21pos) when the team was in possession of the ball.
A magnitude-based inference and correlation analysis were applied. There were different styles of
play, team-A was characterized by greater ball circulation (e.g. higher values of DP, DC, BC and
IRCC) while team-B used a more direct game (lower values in centrality-metrics except with PRP).
Furthermore, TDpos was higher in team-A than in team-B, but those differences disappeared for
TD21pos between teams with the exception of the forwards. Finally, the correlation among
centrality measures and physical performance were higher in team-B. Coaches could identify the
key opponents and players who are linked to them, allowing to adjust performance strategies.
Furthermore, interaction patterns between teammates can be used to identify preferential paths of
cooperation and to take decisions regarding these relations in order to optimize team performance.

ARTICLE HISTORY
Accepted 26 February 2019

KEYWORDS
Match analysis; team sport;
structure of relation; time-
motion; demarcation

Introduction

Network theory can contribute to performance analysis in
invasive team sports by describing the complex and dynamic
features of the interaction between players (Korte & Lames,
2018). Understanding the interaction between players is one
of the central goals of network analysis with the aim to under-
standing how the collective performance may be optimized
(Duch, Waitzman, & Nunes Amaral, 2010) and techniques
developed in this discipline have been applied to the problem
of modelling player interactions (Gudmundsson & Horton,
2016), trying to reveal hidden patterns using a recoding-
passing data tool (Ramos, Lopes, & Araújo, 2018). Gould and
Gatrell’s study (1979/1980) showed how networks can be used
for sports analysis exploring all passes made in the 1977 FA
Cup Final between Liverpool and Manchester United. Recently,
the network-theoretic approach has been more deeply used
because team performances could be linked to specific net-
work properties (Clemente, Martins, Kalamaras, Wong, &
Mendes, 2015b; Clemente, Martins, & Mendes, 2016b; Grund,
2012).

Sequences of passes between players can be represented
as a network with players as the vertices and weighted
edges for the frequency of passes between pairs of players
and so to quantify the passing performance (Clemente,
Martins, Wong, Kalamaras, & Mendes, 2015c; Grund, 2012).
The network process can quantify different levels of analy-
from player-team (micro) such as degree centrality,
sis,

degree prestige, betweenness centrality and closeness cen-
trality (Clemente et al., 2016b, 2016a; Clemente, Silva,
Martins, Kalamaras, & Mendes, 2016c); dependence between
players (meso) such as clustering coefficient or scaled con-
nectivity (Clemente et al., 2015b; Gama, Couceiro, Dias, &
Vas, 2015; Peña & Touchette, 2012); and, the general proper-
ties of a team (macro) such as density, heterogeneity or
network diameter (Clemente, Couceiro, Martins, & Mendes,
2015a; Clemente, Martins, Couceiro, Mendes, & Figueiredo,
2014), allowing to characterize the teammates’
interaction
during the offensive phase, providing specific information
about passes connections that can be useful
for match
analysis (Clemente et al., 2014).

Networks have been studied with several objectives
(Sarmento et al., 2018). For instance, to compare halves in
a match, it was found that clustering coefficient and density
were lower in the second half of the match for a team of the
First Portuguese Soccer League (Clemente et al., 2015a) and
football teams during the FIFA World Cup 2010 (Cotta, Mora,
Merelo, & Merelo-Molina, 2013). This kind of results can be
justified by the more unstructured game (e.g., usually one of
the teams is losing and takes more risks in defence) in second
halves and by greater spaces to exploit counter-attacking
(Clemente et al., 2016b) but also substitutions, the need to
defend the current score or player fatigue could influence
these data. Furthermore, networks have been used for com-
paring playing positions (Clemente et al., 2015c, 2016c; Peña &
are the most
Touchette, 2012). Probably, midfielders

CONTACT J. Castellano
Country (UPV/EHU), Portal de Lasarte 71, Vitoria-Gasteiz 01007, Spain
© 2019 Informa UK Limited, trading as Taylor & Francis Group

julen.castellano@ehu.es

Department of Physical Education and Sport, Faculty of Education and Sport, University of the Basque

2632

J. CASTELLANO AND I. ECHEAZARRA

strategic position (player’s

prominent players in football (Clemente et al., 2015b; Peña &
Touchette, 2012). Their most commonplace on the pitch and
role) within the team
their
(Gonçalves, Figueira, Maçãs, & Sampaio, 2014) could be the
main reason for this. However, positional game demands are
influenced by each team’s style of play (Fernández-Navarro,
Fradua, Zubillaga, Ford, & Y McRobert, 2016), being also
reflected in a different distribution of the properties of net-
works by position (Diquigiovanni & Scarpa, 2018).

Furthermore, general network properties have been stu-
died in association with team performance (Clemente et al.,
2015b; Grund, 2012; Pina, Paulo, & Araújo, 2017).
It seems
there is a good connection between performance and high
general networks values (e.g., density, homogeneity or num-
ber of total connections)
in both English Premier League
(Grund, 2012) and the 2014 FIFA World Cup (Clemente et al.,
2015b), e.g., successful teams have usually more ball posses-
sion (Collet, 2013) and higher values in networks properties.
Nevertheless, this association is not so clear when the analysis
is done with goals scored, overall shots taken and shots on
goal in the 64 matches of the 2014 FIFA World Cup (Clemente
et al., 2015b), and in some cases, greater centralization was
associated with a decline in performance.

Regarding playing position, no new differences exist
depending on the role that players have in the team forma-
tion. One of these first studies that used centrality metrics in
football showed that during the 2008 UEFA European
Championship, 14 out of 20 best individual performances
were by Spanish players, having the greatest centrality to
score in matches (Duch et al., 2010), the first positions
corresponding to midfielders. On the other side, regarding
it is known that midfielders have
the physical dimension,
more physical activity during matches (e.g., total distance
covered) when compared to the other playing positions
(Torreño et al., 2016), being these differences specifically in
an intensity range of between 14 and 21 Km/h (Clemente,
Couceiro, Martins,
Ivanova, & Mendes, 2013). Nevertheless,
high-intensity efforts are closely linked to wingers and for-
wards (Ade, Fitzpatrick, & Bradley, 2016). Furthermore,
it
could be argued that the demand for competition leads to
physical and mental fatigue, which influence collective’ and
individual’ performances. Then,
it would be interesting to
know if a connection exists between the efforts made by
a player, according to the position in the system of play.
Although serious doubts arise about the real importance of
physical performance in relation to success (Carling, 2013), it
would be interesting to know if a player’s degree of partici-
pation and passes to their teammate has anything to do
with a greater need for physical demand in the competition.
Nevertheless, there is a lack of knowledge about whether
there is any connection between physical demands and
centrality metrics based on social network analysis.

Therefore, the aim of this study was to analyse the central-
ity measures in football players and correlate with their phy-
sical demands when the team was in possession of the ball.
Based on revised previous network studies applied to football,
it is hypothesized that there is a correlation between high
values in centrality parameters and physical demands regard-
ing the different playing positions.

Methods

Participants

Two teams were analysed in the current study.
In total 36
matches, 18 matches for each team (first round of the league),
from the Spanish first division (La Liga) were analysed in this
study. In total, 35 individual players (team A = 16 and team B =
19) were observed multiple times and analysed across five
positions as has been previously used (Castellano & Blanco-
Villaseñor, 2015): centre-back (CD, team A n = 4, observations
= 37, and team B n = 5, observations = 38), full-back (FB, team
A n = 4, observations = 31 and, team B n = 6, observations =
32), centre midfielder (CM, team A n = 4, observations = 29
and, team B n = 5, observations = 26), winger (WM, team A n =
5, observations = 9 and, team B n = 4, observations = 9) and
centre forward (CF, team A n = 2, observations = 30 and, team
B n = 3, observations = 15).
Intentionally, teams with very
different styles of play were selected. One of the teams
(team A) was first in the league after the first round and
they had an average of around 65% in ball possession.
The second team (team B) was one of the last three in the
league and with a mean ball possession close to 40%. Both
teams played most of the time with a similar player formation
on the pitch using the 1–4-4–2 playing system, goalkeeper,
defenders, midfielders and strikers, respectively. Nevertheless,
it is necessary to consider the formation from a statical point
of view. The data were processed and classified in accordance
with the principles of the Declaration of Helsinki to ensure that
none of the teams could be identified.

Variables

Players’ centrality measures
For each match, one matrix was completed accumulating all
successful passes done between players from the same team.
Just the offensive phase, the team with possession of the ball,
of the effective playing time, was considered in this study. The
analysis focused on collective offensive processes. Offensive
play is a set of attacking actions performed by a team
between recovering and losing ball possession. A successful
pass is considered when a player of the team in possession of
the ball completes a pass and the team maintains ball posses-
sion after the pass (just one touch to the receiver is enough to
be considered maintaining ball possession). The following
centrality measures were used in this work: degree centrality,
betweenness centrality, degree prestige, closeness centrality and
page rank.

The simplest centrality measure is the number of indivi-
dual ball possessions that each player had in the match,
which is the number of edges incident to a vertex. In some
cases (Clemente et al., 2016c) both in-degree and out-
degree centrality can be distinguished. Regarding this, the
out-degree centrality is simply referred to as degree cen-
trality while the in-degree centrality is usually called the
prestige of a player. Degree centrality (DC) considers the
number of outbound edges, so nodes with higher degree
centrality are connected to more nodes.
it is
usually interpreted as a measure of the activity distribution

In football,

the ball

following,

of the ball in an offensive phase of the play of each player.
Connecting with the previous one, the degree prestige (DP)
is a metric that computes inbound links from other nodes
as indicators of the “prestige” of each node among its peers.
Nodes with high degree prestige are those that receive
many inbound links from other nodes, that is to say, the
number of successfully received passes of a player. In foot-
ball, players with high degree prestige are those whom their
teammates preferred to pass
to more often
(Clemente et al., 2016a). The betweenness centrality (BC) of
a node is the number of times it lies on the shortest path
between two other nodes in the network.
In football, BC
represents how the ball-flow between other players
depends on that particular player
(Peña & Touchette,
2012). This metric gives information about the impact of
that player from the game, either by being isolated by the
opponents. The closeness centrality (IRCC) is the capacity of
a node to connect with all other nodes, directly or indirectly
within a network
so indicates how well-
it provides information
In football
connected a node is.
about how easy it is to reach a particular player within
a team (Peña & Touchette, 2012), so a high value in this
metric indicates that player is requested by the team as
a target to pass the ball (Gonçalves et al., 2017). The page
rank (PRP) is a metric associated with a notion of popularity
in relation to the number of links obtained from popular
nodes and it depends on the scores of all their teammates
and assigns to each player the probability that they will
have the ball after a reasonable number of passes (Peña &
Touchette, 2012).
In football, PRP shows players who are
more likely to keep the ball after a certain number of passes
(Clemente et al., 2016a). In order to reduce the number of
decimals, the value of the PRP variable was multiplied by
100. According to SocNetV© (http://socnetv.org), the formu-
las for centrality measures are the following, according to:
how this network is weighted, the DC and DP index of
u node is the sum of weights of outbound and inbound
edges, respectively, from a node u to all adjacent nodes.
The IRCC index of the u node is the ratio of the fraction of
nodes reachable by node u to the average distance of these
nodes from u. The BC index of a node u is the sum of δ(s,t,
u) for all s,t ∈ V, where δ(s,t,u) is the ratio of all geodesics
between s and t which run through it. The PRP index
requires to calculate a ranking index for each node based
on the structure of its incoming links/edges and the rank of
the nodes linked to it. For each node u the algorithm
counts all
inbound links (edges) to it, but it normalizes
each inbound link from a node v by the outDegree of
v. The PR values correspond to the principal eigenvector
of the normalized link matrix. In weighted relations, like in
this case, each backlink to a node u from another node v is
considered to have weight = 1 but it is normalized by the
sum of outbound edge weights of v. Therefore, nodes with
high outLink weights give a smaller percentage of their PR
to node u.

Players’ physical demands
According to the study by (Castellano, Álvarez-Pastor, &
Bradley, 2014), of connecting physical demands, just to when

JOURNAL OF SPORTS SCIENCES

2633

the ball is in play, the following two-match physical perfor-
mance parameters were analysed with respect to the distance
covered: total distance covered (TDpos), and TD at high-
intensity speed (>21 km/h) when the team had possession of
the ball (TD21pos). Just the displacement done by a player
while the team had possession was considered. Just in this
period, players can pass.

Procedure

In each match for all attacking play, a matrix was developed
that recorded the participation and interaction of teammates.
Thirty-six matrices (18 per team and one per match) were
generated based on the passes between teammates, through
Instat© (https://instatscout.com) reports. Once all centrality
measures were obtained, the starting 11 players who had
not completed the full match, goalkeeper and substitutes
were removed from the subsequent analysis.

To ensure the reliability of the data collecting and codifica-
tion processes a reliability test was conducted by a football
coach with more than 15 years experience, using the Cohen’s
Kappa test. The same randomly selected match was observed,
then compared with the Instat® Report. A Kappa value of 0.93
was obtained after testing one match, so the data quality was
(Robinson & O’Donoghue, 2007). After
optimal
the
matrices were imported to the software SocNetV 2.3
(Kalamaras, 2014) then a set of metrics were applied. This
application allows us to analyze and visualize the social and
mathematical properties of the corresponding social networks
that were out of the scope of this study.

that,

Motion data was obtained from the computerized multi-
camera tracking system (TRACAB®) using the Mediacoach®
software. From this tool, the reports were generated for the
predefined performance indicators. The reliability and valid-
ity of similar video-tracking system has been previously
demonstrated (Di Salvo, Collins, McNeill, & Cardinale, 2006).

Data analysis

Starting from the descriptive analysis of the different physical
and socio-metric variables, correlation analysis techniques
were implemented within the general
linear model. The
results are shown as mean and standard deviation (±SD).
Additionally, magnitude-based inferences were used to ana-
lyse the data, based on recommendations by Batterham and
Hopkins (2006). Differences between players’ position were
assessed via standardized mean differences (Cohen’s d, and
confidence limits at the 95%). The interpretation thresholds for
standardized effect size (ES) were as follows: <0.2 (trivial),
0.2–0.6 (small), 0.6–1.2 (moderate), 1.2–2.0 (large) and >2.0
(very large). Finally, the Pearson correlation coefficient was
calculated to determine whether there was a relationship,
and if this was significant among the analysed variables. To
interpret the results, threshold values for the Pearson correla-
tion coefficient used by Salaj and Marckovic (2011) were used:
low (r ≤ 0.3), moderate (0.3 < r ≤ 0.7) to high (r > 0.7). The
statistical analysis was conducted using SPSS v.25 (IBM corp.,
Chicago,
IL, USA). The significance level was fixed at 0.05
(p < 0.05).

2634

J. CASTELLANO AND I. ECHEAZARRA

Results

Table 1 shows the mean and standard deviation (sd) values for
centrality measures obtained by the different players’ position
in the matches played during the first part of the season. It
seems that two centrality measures are higher for the team A,
except for the variable PRP. Furthermore, this comparison can
be generalized for all players’ position. For example, BC is
higher in team B than in team A for FB, or CF and WM positions
had better results for DC than the same position in the team
B. The magnitude of the effects (the team A with respect to the
team B) regarding players positions for each centrality measure
were (ES and the 95%IC in brackets): a) for CD, BC = 0.1 (−0.1/
0.4), DC = 0.3 (0.1/0.6), DP = 0.5 (0.2/0.7), IRCC = 0.8 (0.6/1.1),
and PRP = −0.7 (−1.0/-0.5); b) for CF, BC = 0.5 (0.3/0.8), DC = 2.1
(1.8/2.4), DP = 1.3 (1.1/1.6), IRCC = 3.0 (2.6/3.4), and PRP = −1.0
(−1.3/-0.7); c) for FB, BC = −0.1 (−0.4/0.1), DC = 0.4 (0.2/0.7), DP =
1.2 (0.9/1.4), IRCC = 1.5 (1.2/1.7), and PRP = −0.2 (−0.5/0.0); d)
for CM, BC = 0.5 (0.3/0.8), DC = 1.8 (1.5/2.0), DP = 1.6 (1.3/1.9),
IRCC = 3.0 (2.6/3.3), and PRP = −1.0 (−1.3/-0.8); e) for WM, BC =
0.7 (0.5/1.0), DC = 2.0 (1.7/2.3), DP = 1.5 (1.2/1.8), IRCC = 3.0 (2.6/
3.3), and PRP = −0.6 (−0.8/-0.3).

Table 2 and Figure 1 show the mean and standard
deviation (sd) values and effect size plot for physical per-
formances obtained by the different players’ position in the
matches played during the first part of the season. There
were differences among the players’ position in physical

performance. Regarding the comparison between teams,
unsurprisingly team A had more ball possession in matches
(65% team A and 40% team B) had more distance covered
in both total and above 21 Km/h in almost all players’
position. When the TD21pos is considered in relative terms
to the TDpos, the profile was similar for some playing
position (CD: 1.9 vs 1.6; FB: 8.5 vs 8.0; CM: and, 3.5 vs 3.2,
all in %) but not for others (CF: 9.5 vs 10.9 and WM: 7.8 vs
14.9), team A and team B, respectively. Exceptionally, CF
and WM, at speeds above 21 Km/h,
in team B they ran
more than team A (400 vs 386 m and 505 vs 359 m,
respectively). Finally, differences among players’ position in
running distances covered in both total and above 21 Km/h
did not have the same profile in both teams, e.g., the CDs
belonging to team B covered less distance than their team-
mates compared with the same position in team A.

Table 3 shows the correlations between the centrality and
physical variables studied. The correlation between physical
demands was higher in the team B than in the team A (0.60 vs.
0.35, respectively). The values show that the centrality mea-
sures correlated only with some of the other centrality vari-
ables (for both teams) and not with the physical variables for
team A but there was moderate correlation in team B (TDpos
vs. DP and TD21pos vs. DC). There were higher correlations
centrality measures in team A than in team B, ranging for the
team A from moderate (BC≈DC and BC≈IRCC) to high (DC≈DP,
DC≈IRCC, DC≈PRP, DP≈IRCC and DP≈PRP) correlations.

Table 1. Mean and standard deviation (sd) for the centrality measures for both teams.

BC

DC

DP

IRCC

PRP(*100)

teamA

teamB

teamA

teamA

teamA

teamB

teamA

teamB

teamB

27.1
9.9

24.8
52.1

19.8
21.0

0.1 (−0.1/0.4)

42.7
86.9

8.8
11.2

9.0
25.0

0.5 (0.3/0.8)
12
14.8
−0.1 (−0.4/0.1)
37.4
93.1

100.4
140.6

0.5 (0.3/0.8)

187.5
325.8

15.6
16.2

0.7 (0.5/1.0)

52.0
123.5

19.7
45.5

34.8
31.4

55.4
21.9

33.2
21.5

54.9
17.7

53.3
21.1

44.5
25.9

0.3 (0.1/0.6)

18.9
10.3

2.1 (1.8/2.4)

25.9
7
0.4 (0.2/0.7)

29.4
9.7

1.8 (1.5/2.0)

20.6
8.8

2.0 (1.7/2.3)

25.6
9.6

teamB

21.2
8.6

32.2
30.1

55.6
19.2

41.4
25.8

51.7
15.8

48.4
17.1

44.7
24.9

0.5 (0.2/0.7)

34.9
9.7

1.3 (1.1/1.6)

19.4
5.9

1.2 (0.9/1.4)

30.5
10.2

1.6 (1.3/1.9)

28.7
6.3

1.5 (1.2/1.8)

25.2
9.9

3.1
1.7

4.3
1.1

3.2
1.2

4.5
1.0

4.1
1.1

3.7
1.4

2.0
0.7

0.8 (0.6/1.1)

1.6
0.6

3.0 (2.6/3.4)

1.8
0.6

1.5 (1.2/1.7)

2.0
0.6

3.0 (2.6/3.3)

1.5
0.5

3.0 (2.6/3.3)

1.8
0.6

3.9
2.16

5.6
1.63

5.4
1.65

5.5
1.37

5.7
1.48

5.1
1.88

5.4
1.99
−0.7 (−1.0/-0.5)
7.3
1.75
−1.0 (−1.3/-0.7)
5.8
1.93
−0.2 (−0.5/0.0)
7.3
2.08
−1.0 (−1.3/-0.8)
6.6
1.59
−0.6 (−0.8/-0.3)
6.3
2.05
−0.6 (−0.9/-0.4)

0.3 (0.1/0.6)

1.0 (0.7/1.2)

1.0 (0.8/1.3)

1.7 (1.4/2.0)

DC is degree centrality, BC is betweenness centrality, DP is degree prestige, PRP is page rank, IRCC is closeness centrality, CD is a centre back, CF is a centre forward,

FB is a fullback defender, CM is a centre midfielder and WM is a winger. ES is effect size.

Table 2. Mean and standard deviation (sd) for the physical demands (m) for both teams.

Variable
TDpos

TD21pos

Team
TeamA
TeamB
ES
TeamA
TeamB
ES

CD
3944
2527

sd
401
375

3.7 (2.9/4.3)
76
41
0.9 (0.4/1.4)

46
27

CF
4044
3682

sd
494
616

FB
4766
3063

sd
528
543

CM
4686
3103

sd
523
513

WM
4610
3382

sd
765
323

0.6 (0.1/1.1)

386
400

132
172
−0.1 (−0.6/0.4)

3.2 (2.3/3.9)

404
246

85
148

1.3 (0.7/1.9)

3.1 (1.8/4.2)

165
99
0.5 (−0.3/1.4)

175
72

1.9 (1.1/2.6)

359
505

209
133
−0.8 (−1.4/-0.1)

TDpos is distance covered while the team was in possession of the ball, TD21pos is the distance covered above 21 Km/h while the team had the possession of the

ball, CD is a centre back, CF is a centre forward, FB is a fullback, CM is a centre midfielder and WM is a winger. ES is the effect size.

Player’s
position

CD
sd
ES
CF
sd
ES
FB
sd
ES
CM
sd
ES
WM
sd
ES
mean
sd
ES

JOURNAL OF SPORTS SCIENCES

2635

B-CDvsCF(TDpos)
A-CDvsCF(TDpos)
B-CDvsCF(TD21pos)
A-CDvsCF(TD21pos)
B-CDvsFB(TDpos)
A-CDvsFB(TDpos)
B-CDvsFB(TD21pos)
A-CDvsFB(TD21pos)
B-CDvsCM(TDpos)
A-CDvsCM(TDpos)
B-CDvsCM(TD21pos)
A-CDvsCM(TD21pos)
B-CDvsWM(TDpos)
A-CDvsWM(TDpos)
B-CDvsWM(TD21pos)
A-CDvsWM(TD21pos)
B-CFvsFB(TDpos)
A-CFvsFB(TDpos)
B-CFvsFB(TD21pos)
A-CFvsFB(TD21pos)
B-CFvsCM(TDpos)
A-CFvsCM(TDpos)
B-CFvsCM(TD21pos)
A-CFvsCM(TD21pos)
B-CFvsWM(TDpos)
A-CFvsWM(TDpos)
B-CFvsWM(TD21pos)
A-CFvsWM(TD21pos)
B-FBvsCM(TDpos)
A-FBvsCM(TDpos)
B-FBvsCM(TD21pos)
A-FBvsCM(TD21pos)
B-FBvsWM(TDpos)
A-FBvsWM(TDpos)
B-FBvsWM(TD21pos)
A-FBvsWM(TD21pos)
B-CMvsWM(TDpos)
A-CMvsWM(TDpos)
B-CMvsWM(TD21pos)
A-CMvsWM(TD21pos)
-8.00 -7.00 -6.00 -5.00 -4.00 -3.00 -2.00 -1.00 0.00 1.00 2.00 3.00 4.00 5.00 6.00 7.00 8.00

80

70

60

50

40

30

20

10

0

Figure 1. The effect size values for the comparison among players’ position (CD is a centre back, CF is a centre forward, FB is a fullback, CM is a centre midfielder
and WM is a winger) regarding the distance covered when the team had possession of the ball in both total (TDpos) and >21 Km/h (TD21pos). A is team A (grey
lines) and B is team B (black lines).

Table 3. Pearson correlation values between centrality measures and physical demands.

teamB

BC
DC
DP
IRCC
PRP
TDpos
TD21pos

BC

.361**
.337**
.351**
−.045
.117 −.067

DC
.337**

.488**
.422**
.078 .133
−.361**

.158 .340**
.633**
.253**
The Pearson correlation has been calculated just for each team independently. DC is degree centrality, BC is betweenness centrality, DP is degree prestige, PRP is
page rank, IRCC is closeness centrality, TDpos is distance covered while the team was in ball possession, TD21pos is the distance covered above 21 Km/h while
the team had the ball possession, * is p < 0.05 and ** is p < 0.01 (bilateral).

.036 −.048
−.238**

.209*
.099 .597**

PRP
.274**
.677**
.725**
.678**

TDpos
.082 .090
.158 .188*
.161 TD21pos
−.192*
−.007
.103 −.008
.195*
.348**

DP
.264**
.935**

teamA

IRCC
.300**
.939**
.893**

Discussion

The aim of this study was to investigate the correlation
between centrality measures and physical demands of players
in two professional football teams. This is the first piece of
work that relates the performance placed on professional

footballers in both physical and tactical demands (e.g., cen-
trality measures from a network approach) in elite football
competition. The main results were: 1) Both teams showed
different centrality metrics, the best-placed team having the
highest values (except for the PRP variable), while these differ-
ences were not the same for all positions; 2) Total distance run

2636

J. CASTELLANO AND I. ECHEAZARRA

was significantly higher in team A, however the differences in
TD21pos were not so clear and even the team B’s WM position
covered more distance, and; 3) The data did not show statis-
tical correlations between the level of centrality and physical
demands, specifically for the team A and additionally, the
centrality measures (DC, DP, IRCC and PRP) had a moderate
and high correlation among them in team A, not for team B.
Unlike the previous study (Clemente et al., 2016a) where
centrality metrics differences were not found among the four
teams belonging to the Spanish and English top tier divisions,
in this current study both teams showed very different cen-
trality-mean values, team A being significantly superior to
team B. Probably unlike Clemente et al. (2016a) where the
first-four best placed teams of both leagues were analysed
and had similar playing styles (e.g., high percentage of ball
possession in their offensive play), the two teams used in this
current study with different playing styles (e.g., indirect style
with 65% average possession for
team A, while team
B averaged 40%) could be one of the reasons. However, not
all the centrality metrics were higher for team A, the four
centrality measures were higher for the team A with a small
magnitude effect in BC and but large in IRCC, whilst the values
for DC and DP were moderate. Team A have much higher
values than team B in four of the five centrality variables,
maybe because there are many more connections between
all the positions of team A. There were many passes because
of their indirect style or positional play. However, the higher
team B must be highlighted as it has
PRP variable for
a moderate effect. PRP depends on the connection between
all teammates and must be calculated in a joint manner (Peña
& Touchette, 2012), it is likely that the lower number of total
passes by team B, make their players more “popular” because
of the greater importance that each of their connections
acquires, hence explaining the before-mentioned values.

In the specific case of players’ positions comparison, statis-
tical differences among them were observed. As in previous
studies (Clemente et al., 2015c, 2016c) where midfielders who
played in the FIFA World Cup 2014 had greater centrality
values (e.g., betweenness and dominance),
in this current
study, CM and WM for both teams had higher values of
centrality for all the variables in both teams, although in the
team B the positional centrality metrics were more distributed.
DC and IRCC metrics specially stand out for the CM position,
which means that this position, in addition to being the one
that passes the most, serves as a connection between the
different players of
the team (as a connecting bridge,
Gonçalves et al., 2017), that is to say, it unites the progressive
game of the team (Clemente et al., 2015a; Peña & Touchette,
2012). Also, the CF position in both team tends to have higher
DP values in both teams, similar to previous studies (Clemente
et al., 2015c, 2016c) due to their role on the pitch being found
in the final offensive phase (Peña & Touchette, 2012).

Nevertheless, the centrality measures of a player’s tactical
position cannot be generalized in both teams. For example, BC
is higher in team B than in team A for FB, or whilst the WM in
team A and the MC in team B had higher values in the BC
variable. These differences could be justified because, on the
one hand the FB appears to participate in offensive tasks of
team B, helping out in midfield (not connecting inside the

effective area of the rival team, e. g., with CM) while almost all
demarcations of the team A are collaborating on the offensive
phase. However, the positions that work as a connection with
the other positions could be a consequence of different play-
ing styles between the two analysed teams (Fernández-
Navarro et al., 2016). Also, shorter team B pass sequences
mean that the midfielders (MC), together with the DC, string
together that capacity to connect to the rest of the players,
unlike what happens in team A, where the team is able to
extend possession and, therefore bring the wingers into play,
they in turn seem to possess the necessary technical-strategic
capabilities to continue ball possession to other areas and
players.

In relation to physical demand,

the distance-travelled
values, not only total but accumulated at speeds above
21 Km/h, were higher for team A than team B. The reason is
quite obvious, team A had more ball possession and therefore
more time to run. Similar to what Hoppe and colleagues
(Hoppe, Slomka, Baumgart, Weber, & Freiwald, 2015) found
in Bundesliga matches, the total distance run with ball posses-
sion positively correlated with the accumulated points at the
end of the championship, not because they were faster with
the ball but because the better-placed teams had the ball
longer and, therefore accumulated more distance.

However, it should be mentioned that players did not have
the same profile in both teams and there were differences
among players’ position in running distances covered in both
total and above 21 Km/h. The TDpos covered by the positions
FB, CM and WM in team A was similar to each other and
superior with respect to CD and CF, with a moderate-long
magnitude. However, for team B only the CD position ran
less than the rest of the positions with possession of the
ball, with a magnitude of effect from large to very large. In
addition, unlike the team A, CF ran more when they had the
ball, with a long magnitude, more than FB and CM. On the
other hand, the differences between positions were more
noticeable when the variable used was TD21pos, especially
in team B, where a range of between 41 m of CDs and
505 m of WM was covered.

The range was lower for team A (from 76 m to 404 m).
When the teams were compared, exceptionally, the CF and
WM players, at speeds of above 21 Km/h, team B ran more
than team A (400 vs 386 m and 505 vs 359 m, respectively). It
should also be noted that the difference in the distance
accumulated at CF high intensity has a very large magnitude
and that could be justified by the usual participation in the
offensive phase of this position. It seems that different styles
of play are also reflected in the physical requirements of the
game, different needs for the same position in both teams.
The more direct style of the team B could lead to requiring
more activity, especially at high intensity, to the attacking
players, responsible for competing long balls in the oppo-
nent’s area.

Lastly, in relation to the correlations that have been esti-
mated between the centrality metrics and the physical
demands, several aspects can be discussed. Firstly, unlike
team A where TDpos had low correlation (r > 0.35) with
TD21pos,
in team B it correlated moderately (r > 0.60).
A more direct style and, therefore, faster in displacements

and with a shorter duration, may have caused the efforts
made by team B to be reduced practically to high-speed
activities, which would justify the high correlation with the
distance accumulated while the team had possession of the
ball. However, in team A, due to its indirect style of play and,
therefore, with a greater participation of all the positions in
the offensive game, only some positions accumulated distance
at high intensity (TD21pos). On the other side, the high corre-
lation shown between the centrality metrics DP, IRCC and PRP
in team A and not in team B, shows, on the one hand, that the
game style of team A is based more on a combinative game
and, on the other, that probably these three variables are
assuming some redundancy in the information provided.
Finally, when the relationships between physical demands
and those of centrality are valued,
it has been possible to
see a greater correlation between both dimensions in team
B’s game model, fundamentally based on a style of play with
balls placed to a running WM or CF., which could justify these
relationships between small (TD21pos vs DC) and moderate
(TDpos vs. DP) between physical demands and centrality and
metrics. Probably, the result is a consequence of the playing
style of the better team, and having more skilful players.

the performance in football

One of the limitations of the study was the high standard
deviations values for some variables, then caution is needed
when interpreting the results, understanding the inherent
variability of
(Carling, 2013).
Other contextual variable limitations could not have been
included such as the score, playing home or away, the level
of the rivals, etc., which could condition the way teams play
(Fernández-Navarro, Fradua, Zubillaga, & Mcrobert, 2018). The
changes to the players’ position or the team’s playing system
could change centrality measures or physical demands. For
this reason, the inclusion of more teams and more playing
systems from the same season and league could give us the
big picture about how teams play and work with a preferred
incorporating
style of play. A new proposal
situational variables in the analysis (e.g., place, momentary
result, opponent’s level among others) with which to contex-
tualize both the relational and the conditional, as parts of the
particular game model of the teams. Nevertheless, we con-
sider this study as the start for future studies. Concerning the
dynamic feature of the network analysis implemented, we
have just focused on the dynamics of the network and not
on the dynamics of the network (Correa da Rocha, 2011). It
would be very interesting to know about networks as
a function of time, that is, dynamics concerned with changes
in the network structure itself, e.g., how the players’ positions
can provide information on a possible pass or player action.
Furthermore, other dimensions (information) could be added
to the passes such as geographical space, order o sequence,
length, quality, etc. in order to deeply capture the relationship
of the player in the team.

is warranted,

Conclusion

The main conclusion of the study is that different styles of
play, greater circulation of ball or models that enhance the
exploration of a more direct game, could be identified from

JOURNAL OF SPORTS SCIENCES

2637

the metrics of centrality and physical performance. This type
of analysis that combines the relational and physical dimen-
sion lets us know the key positions as well as their operational
dynamics, being able to be a strategy both in the construction
of the tactical work of the team itself and in order to identify
relevant aspects in the game of the rival. Coaches could use
this information to design appropriate training tasks trying to
stimulate physical and technic-tactical content according to
players’ position in order to replicate match demands.

Disclosure statement

No potential conflict of interest was reported by the authors.

References

Ade, J., Fitzpatrick, J., & Bradley, P. S. (2016). High-intensity efforts in elite
soccer matches and associated movement patterns, technical skills and
tactical actions. Information for position-specific training drills. Journal
of Sports Sciences, 34(24), 2205–2214.

Batterham, A. M., & Hopkins, W. G.

magnitudes.
Performance, 1(1), 50–57.

International

(2006). Making inferences about
and

Physiology

Sports

of

Journal

Carling, C. (2013). Interpreting physical soccer? Should we be more prag-

matic in our approach? Sports Medicine, 43(8), 655–663.

Castellano, J., Álvarez-Pastor, D., & Bradley, P. S. (2014). Evaluation of
and
soccer:

research using computerised tracking systems
Prozone®)
A systematic review. Sports Medicine, 44(5), 701–712.

to analyse physical performance

(Amisco®

in elite

Castellano, J., & Blanco-Villaseñor, A. (2015). Análisis de la variabilidad de
desplazamiento de futbolistas de élite durante una temporada compe-
titiva a partir de un modelo mixto multivariable. Cuadernos de
Psicologia del Deporte, 15, 161–168.

Clemente, F. M., Couceiro, M. S., Martins, F. M. L.,

Ivanova, M. O., &
Mendes, R. (2013). Activity profiles of soccer players during the 2010
World Cup. Journal of Human Kinetics, 38(1), 201–211.

Clemente, F. M., Couceiro, M. S., Martins, F. M. L., & Mendes, R. (2015a).
Using network metrics in soccer: A macro-analysis. Journal of Human
Kinetics, 45(1), 123–134.

Clemente, F. M., Martins, F. M. L., Couceiro, M. S., Mendes, R. S., &
Figueiredo, A. J. (2014). A network approach to characterize the team-
mates’ interactions on football: A single match analysis. Cuadernos de
Psicología Del Deporte, 14(3), 141–148.

Clemente, F. M., Martins, F. M. L., Kalamaras, D., Wong, D. P., &
Mendes, R. S. (2015b). General network analysis of national soccer
teams in FIFA World Cup 2014.
International Journal of Performance
Analysis in Sport, 15(1), 80–96.

Clemente, F. M., Martins, F. M. L., & Mendes, R. S. (2016b). Analysis of
scored and conceded goals by a football team throughout a season:
A network analysis. Kinesiology, 48(1), 103–114.

Clemente, F. M., Martins, F. M. L., Wong, D. P., Kalamaras, D., &
Mendes, R. S. (2015c). Midfielder as the prominent participant in the
building attack: A network analysis of national teams in FIFA World Cup
International Journal of Performance Analysis in Sport, 15(2),
2014.
704–722.

Clemente, F. M., Oliveira, F. J. N., Martins, F. M. L., Mendes, R. S.,
Figueiredo, A. J., Wong, D. P., & Kalamaras, D. (2016a). Network struc-
ture and centralization tendencies in professional football teams from
Spanish La Liga and English Premier leagues. Journal of Human Sport
and Exercise, 11(3), 376–389.

Clemente, F. M., Silva, F., Martins, F. M. L., Kalamaras, D., & Mendes, R. S.
(2016c). Performance analysis tool for network analysis on team sports:
A case study of FIFA Soccer World Cup 2014. Proceedings of the
Journal of Sports
institution of mechanical engineers, Part P.
Engineering and Technology, 230(3), 158–170.

2638

J. CASTELLANO AND I. ECHEAZARRA

Collet, C. (2013). The possession game? A comparative analysis of ball
retention and team success in European and international football,
2007–2010. Journal of Sports Sciences, 31(2), 123–136.

Correa da Rocha, L. E. (2011). Exploring patterns of empirical networks
(Doctoral Thesis). Department of Physics, Umeâ University. https://
www.diva-portal.org/smash/get/diva2:439205/FULLTEXT01.pdf

Cotta, C., Mora, A. M., Merelo, J. J., & Merelo-Molina, C. (2013). A network
analysis of the 2010 FIFA world cup champion team play. Journal of
Systems Science and Complexity, 26(1), 21–42.

Di Salvo, V., Collins, A., McNeill, B., & Cardinale, M. (2006). Validation of
Prozone: A new video-based performance analysis system. International
Journal of Performance Analysis in Sport, 6, 108–119.

Diquigiovanni & Scarpa. (2018). Analysis of association football playing
styles: An innovative method to cluster networks. Retrieved from
https://arxiv.org/abs/1805.10933

Duch, J., Waitzman, J. S., & Nunes Amaral, L. A. (2010). Quantifying the
performance of individual players in a team activity. PloS one, 5(6), 1–7.
Fernández-Navarro, J., Fradua, L., Zubillaga, A., Ford, P. R., & Y McRobert, A. P.
(2016). Attacking and defensive styles of play in soccer: Analysis of Spanish
and English elite teams. Journal of Sports Sciences, 34(24), 2195–2204.
Fernández-Navarro, J., Fradua, L., Zubillaga, A., & Mcrobert, A. P. (2018).
Influence of contextual variables on style of play in soccer. International
Journal of Performance Analysis in Sport, 18(3), 423–436.

Gama, J., Couceiro, M., Dias, G., & Vas, V. (2015). Small-world networks in
professional football: Conceptual model and data. European Journal of
Movement, 35, 85–113.

Gonçalves, B. V., Coutinho, D., Santos, S., Lago-Peñas, C., Jiménez, S., &
Sampaio, J. (2017). Exploring team passing networks and player move-
ment dynamics in youth association football. PloS one, 1(31), 1–13.
Gonçalves, B. V., Figueira, B. E., Maçãs, V., & Sampaio, J. (2014). Effect of
player position on movement behaviour, physical and physiological
performances during an 11-a-side football game. Journal of Sports
Sciences, 32(2), 191–199.

Gould, P., & Gatrell, A. (1979/1980). A structural analysis of a game: The liverpool
vs. Manchester united cup final of 1977. Social Networks, 2(3), 253–273.
Grund, T. U. (2012). Network structure and team performance: The case of
english premier league soccer teams. Social Networks, 34, 682–690.

Gudmundsson, J., & Horton, M. (2016). Spatio-temporal analysis of team

sports: A survey. doi:10.1145/3054132

Hoppe, M. W., Slomka, M., Baumgart, C., Weber, H., & Freiwald, J. (2015).
Match running performance and success across a season in German
Bundesliga soccer teams. International Journal of Sports Medicine, 36
(07), 563–566.

Kalamaras, D. (2014). The SocNetV manual social networks visualizer (2014).

Retrievd from http://socnetv.org/

Korte & Lames. (2018). Characterizing different team sports using network

analysis. Current Issue in Sport Science, 3, 005.

Peña, J. L., & Touchette, H. (2012). A network theory analysis of football
strategies. In C. Clanet (Ed.), Sports physics: Proc. Euromech physics of
sports conference (pp. 517–528). Retrieved from https://arxiv.org/abs/
1206.6904

Pina, T. J., Paulo, A., & Araújo, D. (2017). Network characteristics of success-
ful performance in association football. A study on the UEFA cham-
pions
doi:10.3389/
fpsyg.2017.01173

Psychology,

Frontiers

league.

8(July).

in

Ramos, J., Lopes, R. J., & Araújo, D. (2018). What’s next in complex net-
works? capturing the concept of attacking play in invasive team sports.
Sports Medicine, 48(1), 17–28.

Robinson, G., & O’Donoghue, P. (2007). A weighted kappa statistic for
International

reliability testing in performance analysis of sport.
Journal of Performance Analysis in Sport, 7(1), 12–19.

Salaj, S., & Marckovic, G. (2011). Specificity of jumping, sprinting, and quick
change of direction motor abilities. Journal of Strength Conditioning and
Research, 25(5), 1249–1255.

Sarmento, H., Clemente, F. M., Araújo, D., Davids, K., McRobert, A., &
Figueiredo, A. (2018). What performance analysts need to know about
(2012–2016): A systematic
research trends in association football
review. Sports Medicine, 48(4), 799–836.

Torreño, N., Munguía-Izquierdo, D., Coutts, A., Sáez de Villareal, E., Asian-
Clemente, J., & Suarez-Arrones, L. (2016). Relationship between external
and internal loads of professional soccer players during full matches in
official games using global positioning systems and heart-rate
technology.
and
International
Performance, 11(7), 940–946.

Physiology

Journal

Sports

of

