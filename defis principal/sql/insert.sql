-- 1. Insertion des années (2006 à 2046) dans la table categories
INSERT INTO categories (annee) VALUES
('2006'), ('2007'), ('2008'), ('2009'), ('2010'),
('2011'), ('2012'), ('2013'), ('2014'), ('2015'),
('2016'), ('2017'), ('2018'), ('2019'), ('2020'),
('2021'), ('2022'), ('2023'), ('2024'), ('2025'),
('2026'), ('2027'), ('2028'), ('2029'), ('2030'),
('2031'), ('2032'), ('2033'), ('2034'), ('2035'),
('2036'), ('2037'), ('2038'), ('2039'), ('2040'),
('2041'), ('2042'), ('2043'), ('2044'), ('2045'),
('2046');

-- 2. Insertion des articles (de 2006 à 2046) en récupérant dynamiquement l'id de l'année

-- 2006
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Twitter', 'Lancement du réseau de microblogging qui transforme la diffusion de l''information en temps réel.'
FROM categories WHERE annee = '2006';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Déclassement de Pluton', 'L''Union astronomique internationale redéfinit le statut de planète, rétrogradant Pluton en planète naine.'
FROM categories WHERE annee = '2006';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Nintendo Wii', 'Démocratisation du jeu vidéo grand public grâce aux manettes à détection de mouvement.'
FROM categories WHERE annee = '2006';

-- 2007
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Premier iPhone', 'Apple révolutionne la téléphonie en imposant l''écran tactile multipoint et l''internet mobile.'
FROM categories WHERE annee = '2007';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Cellules souches iPS', 'Shinya Yamanaka parvient à reprogrammer des cellules adultes en cellules souches pluripotentes, évitant le recours aux embryons.'
FROM categories WHERE annee = '2007';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Crise des subprimes', 'Effondrement du marché immobilier américain qui déclenche une crise financière planétaire.'
FROM categories WHERE annee = '2007';

-- 2008
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Android et App Store', 'Lancement des écosystèmes d''applications mobiles qui créent une nouvelle économie numérique.'
FROM categories WHERE annee = '2008';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Mise en service du LHC', 'Le CERN démarre le plus grand accélérateur de particules au monde près de Genève.'
FROM categories WHERE annee = '2008';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Faillite de Lehman Brothers', 'Point culminant de la crise financière mondiale, provoquant une récession historique.'
FROM categories WHERE annee = '2008';

-- 2009
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Création du Bitcoin', 'Satoshi Nakamoto lance la première cryptomonnaie décentralisée basée sur la technologie Blockchain.'
FROM categories WHERE annee = '2009';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Eau sur la Lune', 'La sonde LCROSS de la NASA confirme la présence de glace d''eau dans les cratères polaires lunaires.'
FROM categories WHERE annee = '2009';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Pandémie H1N1 et élection de Barack Obama', 'Première crise sanitaire mondiale du XXIe siècle et arrivée du premier président afro-américain aux États-Unis.'
FROM categories WHERE annee = '2009';

-- 2010
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Lancement de l''iPad', 'Popularisation massive du format tablette tactile entre le smartphone et l''ordinateur portable.'
FROM categories WHERE annee = '2010';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Première cellule synthétique', 'L''équipe de Craig Venter crée une bactérie contrôlée par un génome entièrement fabriqué en laboratoire.'
FROM categories WHERE annee = '2010';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Printemps arabe', 'Vague de contestations populaires et de révolutions démarrant en Tunisie et s''étendant au Moyen-Orient.'
FROM categories WHERE annee = '2010';

-- 2011
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Lancement de Siri', 'Intégration du premier assistant vocal intelligent grand public sur smartphone.'
FROM categories WHERE annee = '2011';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Accélération de l''expansion de l''Univers', 'Le prix Nobel récompense la découverte de l''énergie noire qui accélère l''expansion cosmique.'
FROM categories WHERE annee = '2011';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Catastrophe de Fukushima', 'Un séisme et un tsunami provoquent un accident nucléaire majeur au Japon, relançant le débat sur l''atome.'
FROM categories WHERE annee = '2011';

-- 2012
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Percée du Deep Learning', 'Le réseau neuronal AlexNet écrase la concurrence en reconnaissance d''images, lançant le boom moderne de l''IA.'
FROM categories WHERE annee = '2012';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Boson de Higgs', 'Le CERN annonce la découverte de cette particule fondamentale qui explique la masse de la matière.'
FROM categories WHERE annee = '2012';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Rover Curiosity sur Mars', 'Atterrissage réussi du laboratoire mobile de la NASA pour étudier l''habitabilité passée de la planète rouge.'
FROM categories WHERE annee = '2012';

-- 2013
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Essor de la 4G', 'Généralisation du très haut débit mobile permettant le streaming vidéo et les applications gourmandes en mobilité.'
FROM categories WHERE annee = '2013';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'CRISPR-Cas9', 'Mise au point des « ciseaux moléculaires », une méthode simple et précise pour modifier l''ADN.'
FROM categories WHERE annee = '2013';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Révélations d''Edward Snowden', 'Divulgation des programmes de surveillance de masse menés par les agences de renseignement américaines.'
FROM categories WHERE annee = '2013';

-- 2014
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Amazon Echo / Alexa', 'Apparition des enceintes connectées à commande vocale au cœur des foyers.'
FROM categories WHERE annee = '2014';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Mission Rosetta / Philae', 'L''Agence spatiale européenne réussit le premier atterrissage historique d''un robot sur une comète.'
FROM categories WHERE annee = '2014';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Épidémie d''Ebola', 'Grave crise sanitaire en Afrique de l''Ouest mobilisant la communauté médicale internationale.'
FROM categories WHERE annee = '2014';

-- 2015
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Fusées réutilisables SpaceX', 'Premier atterrissage vertical réussi du premier étage d''une fusée Falcon 9, réduisant drastiquement le coût de l''accès à l''espace.'
FROM categories WHERE annee = '2015';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Ondes gravitationnelles', 'Première détection directe de ces ondulations de l''espace-temps prédites par Albert Einstein un siècle plus tôt.'
FROM categories WHERE annee = '2015';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Accord de Paris (COP21)', 'Premier traité universel engageant 195 pays à limiter le réchauffement climatique sous les 2 °C.'
FROM categories WHERE annee = '2015';

-- 2016
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Victoire d''AlphaGo', 'L''IA de Google DeepMind bat le champion du monde du jeu de Go, réputé trop complexe pour les machines.'
FROM categories WHERE annee = '2016';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Proxima Centauri b', 'Découverte d''une exoplanète rocheuse située dans la zone habitable de l''étoile la plus proche du Soleil.'
FROM categories WHERE annee = '2016';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Vote du Brexit', 'Le Royaume-Uni décide par référendum de quitter l''Union européenne, provoquant une onde de choc politique.'
FROM categories WHERE annee = '2016';

-- 2017
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Architecture Transformer', 'Des chercheurs de Google publient l''algorithme fondateur qui permettra la naissance des grands modèles de langage (LLM).'
FROM categories WHERE annee = '2017';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Fusion d''étoiles à neutrons', 'Observation simultanée par ondes gravitationnelles et télescopes révélant l''origine des métaux lourds comme l''or.'
FROM categories WHERE annee = '2017';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Mouvement #MeToo', 'Libération mondiale de la parole sur les violences sexuelles et sexistes via les réseaux sociaux.'
FROM categories WHERE annee = '2017';

-- 2018
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Tesla Model 3', 'Démocratisation de la voiture électrique longue autonomie à grande échelle industrielle.'
FROM categories WHERE annee = '2018';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Bébés génétiquement modifiés', 'Un chercheur chinois annonce la naissance des premiers humains au génome modifié par CRISPR, suscitant un tollé éthique.'
FROM categories WHERE annee = '2018';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Gilets Jaunes et grèves climatiques', 'Montée des contestations sociales liées au pouvoir d''achat et mobilisation mondiale de la jeunesse pour le climat.'
FROM categories WHERE annee = '2018';

-- 2019
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Déploiement de la 5G', 'Lancement des premiers réseaux mobiles de cinquième génération et annonce de la suprématie quantique par Google.'
FROM categories WHERE annee = '2019';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Première image d''un trou noir', 'Le réseau mondial de radiotélescopes EHT dévoile la silhouette du trou noir supermassif M87*.'
FROM categories WHERE annee = '2019';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Incendie de Notre-Dame de Paris', 'La cathédrale emblématique est ravagée par les flammes, déclenchant un élan mondial de reconstruction.'
FROM categories WHERE annee = '2019';

-- 2020
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Généralisation du télétravail', 'Bascule massive des entreprises vers le travail à distance et les outils collaboratifs numériques.'
FROM categories WHERE annee = '2020';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Vaccins à ARN messager', 'Développement en un temps record d''une nouvelle génération de vaccins contre le coronavirus.'
FROM categories WHERE annee = '2020';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Pandémie de COVID-19', 'Crise sanitaire mondiale entraînant des confinements inédits et une paralysie temporaire de l''économie.'
FROM categories WHERE annee = '2020';

-- 2021
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Essor des NFT et du Métavers', 'Explosion spéculative autour des actifs numériques certifiés et investissements massifs dans les mondes virtuels.'
FROM categories WHERE annee = '2021';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Télescope spatial James Webb', 'Lancement du successeur de Hubble, capable d''observer les premières galaxies de l''Univers.'
FROM categories WHERE annee = '2021';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Crise énergétique mondiale', 'Reprise économique post-COVID provoquant de fortes tensions sur les prix de l''énergie et les chaînes logistiques.'
FROM categories WHERE annee = '2021';

-- 2022
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Lancement de ChatGPT', 'OpenAI met l''IA générative conversationnelle entre les mains du grand public, déclenchant une révolution technologique.'
FROM categories WHERE annee = '2022';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Percée dans la fusion nucléaire', 'Le laboratoire américain NIF obtient pour la première fois un gain net d''énergie lors d''une réaction de fusion.'
FROM categories WHERE annee = '2022';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Invasion de l''Ukraine', 'Retour d''un conflit armé de haute intensité aux portes de l''Europe, bouleversant la géopolitique mondiale.'
FROM categories WHERE annee = '2022';

-- 2023
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'IA multimodale (GPT-4, Midjourney)', 'Les intelligences artificielles maîtrisent simultanément le texte, l''image, le code et la voix.'
FROM categories WHERE annee = '2023';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Thérapies géniques CRISPR approuvées', 'Premières autorisations médicales officielles de traitements basés sur l''édition génétique (contre la drépanocytose).'
FROM categories WHERE annee = '2023';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Record de chaleur et médicaments GLP-1', 'L''année 2023 bat tous les records climatiques tandis que les traitements anti-obésité (type Ozempic) révolutionnent la médecine.'
FROM categories WHERE annee = '2023';

-- 2024
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Agents IA autonomes et vidéo (Sora)', 'L''IA passe de la simple génération de texte à l''exécution de tâches complexes et à la création vidéo réaliste.'
FROM categories WHERE annee = '2024';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Xénogreffe rénale réussie', 'Première transplantation d''un rein de porc génétiquement modifié sur un patient humain vivant.'
FROM categories WHERE annee = '2024';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'JO de Paris 2024 et super-année électorale', 'Plus de la moitié de la population mondiale est appelée aux urnes lors d''une année marquée par les Jeux Olympiques en France.'
FROM categories WHERE annee = '2024';

-- 2025
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Robots humanoïdes en industrie', 'Déploiement des premiers robots bipèdes autonomes dans les usines automobiles et les entrepôts logistiques.'
FROM categories WHERE annee = '2025';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Ordinateurs quantiques à correction d''erreurs', 'Franchissement d''un seuil clé rendant les calculs quantiques nettement plus fiables.'
FROM categories WHERE annee = '2025';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Régulation mondiale de l''IA', 'Entrée en vigueur progressive des grands cadres législatifs (comme l''AI Act européen) encadrant les risques de l''IA.'
FROM categories WHERE annee = '2025';

-- 2026
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'IA agentique native', 'Les assistants autonomes capables de piloter des logiciels à la place de l''utilisateur s''intègrent directement dans les smartphones et PC.'
FROM categories WHERE annee = '2026';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Mission lunaire Artemis II', 'Premiers résultats du retour d''astronautes en orbite autour de la Lune après plus de 50 ans d''absence.'
FROM categories WHERE annee = '2026';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Coupe du Monde 2026', 'Compétition organisée conjointement par les États-Unis, le Canada et le Mexique dans un contexte d''accélération de la transition énergétique.'
FROM categories WHERE annee = '2026';

-- 2027
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Taxis volants autonomes (eVTOL)', 'Premières lignes commerciales urbaines de navettes électriques à décollage vertical dans plusieurs mégapoles.'
FROM categories WHERE annee = '2027';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Retour d''échantillons martiens', 'Lancement de la mission conjointe visant à rapporter sur Terre les roches collectées par le rover Perseverance.'
FROM categories WHERE annee = '2027';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Taxes carbone aux frontières', 'Généralisation des mécanismes d''ajustement carbone imposant des droits de douane sur les produits importés les plus polluants.'
FROM categories WHERE annee = '2027';

-- 2028
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Lunettes de réalité augmentée légères', 'Apparition de lunettes connectées discrètes affichant des informations en surimpression, amorçant le remplacement du smartphone.'
FROM categories WHERE annee = '2028';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Vaccins personnalisés contre le cancer', 'Premiers traitements à ARN messager conçus sur mesure à partir du profil génétique de la tumeur de chaque patient.'
FROM categories WHERE annee = '2028';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, '6G expérimentale et JO de Los Angeles', 'Premiers tests grandeur nature des réseaux 6G ultra-rapides lors des Jeux Olympiques américains.'
FROM categories WHERE annee = '2028';

-- 2029
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Robots domestiques polyvalents', 'Commercialisation à prix abordable des premiers robots capables d''effectuer des tâches ménagères complexes.'
FROM categories WHERE annee = '2029';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Connectome cérébral d''un mammifère', 'Cartographie intégrale des connexions neuronales du cerveau d''une souris, ouvrant la voie à une meilleure compréhension du cerveau humain.'
FROM categories WHERE annee = '2029';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Droit à la déconnexion cognitive', 'Adoption de lois protégeant les citoyens contre l''exploitation commerciale des données cérébrales et l''hyper-sollicitation numérique.'
FROM categories WHERE annee = '2029';

-- 2030
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Informatique quantique industrielle', 'Premiers ordinateurs quantiques tolérants aux pannes utilisés pour concevoir de nouveaux matériaux et engrais moins polluants.'
FROM categories WHERE annee = '2030';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Atterrissage d''Artemis III', 'Retour d''êtres humains sur le sol lunaire, près du pôle Sud, pour explorer les réserves de glace.'
FROM categories WHERE annee = '2030';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Pic des émissions fossiles', 'Bilan des Objectifs de Développement Durable de l''ONU marquant le début du déclin structurel de la consommation de pétrole et de charbon.'
FROM categories WHERE annee = '2030';

-- 2031
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Interfaces cerveau-machine non invasives', 'Casques et capteurs externes permettant de contrôler des appareils par la pensée sans chirurgie.'
FROM categories WHERE annee = '2031';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Biosignatures sur des exoplanètes', 'Le télescope géant ELT détecte des combinaisons de gaz (oxygène, méthane) suggérant une activité biologique hors du Système solaire.'
FROM categories WHERE annee = '2031';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Base lunaire permanente', 'Installation des premiers modules habitables durables sur la Lune et en orbite lunaire (station Gateway).'
FROM categories WHERE annee = '2031';

-- 2032
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Informatique biologique (organoïdes)', 'Utilisation de cultures de neurones biologiques couplées à des puces pour effectuer des calculs IA à très faible consommation d''énergie.'
FROM categories WHERE annee = '2032';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Organes bio-imprimés en 3D', 'Premières greffes réussies de tissus complexes (foie, pancréas) imprimés à partir des propres cellules du patient.'
FROM categories WHERE annee = '2032';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Traités internationaux de dessalement', 'Face aux sécheresses chroniques, création d''alliances mondiales pour déployer des usines de dessalement alimentées par énergies propres.'
FROM categories WHERE annee = '2032';

-- 2033
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Véhicules autonomes de niveau 5', 'Autorisation des voitures sans volant ni pédales dans la majorité des centres urbains mondiaux.'
FROM categories WHERE annee = '2033';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Inversion du vieillissement cellulaire', 'Essais cliniques validant le rajeunissement partiel de certains tissus humains grâce à la reprogrammation épigénétique.'
FROM categories WHERE annee = '2033';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Revenu universel expérimental', 'Mise en place à grande échelle d''allocations universelles dans plusieurs pays pour compenser l''automatisation massive des emplois.'
FROM categories WHERE annee = '2033';

-- 2034
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Réacteurs à fusion commerciaux', 'Raccordement aux réseaux électriques des premiers démonstrateurs industriels produisant une énergie abondante et décarbonée.'
FROM categories WHERE annee = '2034';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Exploration des océans d''Europe', 'La sonde Europa Clipper analyse les panaches d''eau de cette lune de Jupiter à la recherche de conditions favorables à la vie.'
FROM categories WHERE annee = '2034';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Géo-ingénierie solaire encadrée', 'L''ONU adopte un traité strict régulant les expérimentations visant à réfléchir une fraction du rayonnement solaire pour refroidir la Terre.'
FROM categories WHERE annee = '2034';

-- 2035
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'IA générale scientifique (AGI)', 'Systèmes d''intelligence artificielle capables d''élaborer seuls des hypothèses scientifiques, de concevoir des expériences et de publier des découvertes.'
FROM categories WHERE annee = '2035';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Éradication de maladies génétiques', 'L''édition génétique et épigénétique permet d''éliminer durablement des pathologies héréditaires graves dès le diagnostic.'
FROM categories WHERE annee = '2035';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Fin des voitures thermiques neuves', 'Entrée en vigueur de l''interdiction de vente de véhicules neufs à essence ou diesel en Europe et dans plusieurs grandes économies.'
FROM categories WHERE annee = '2035';

-- 2036
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Matériaux programmables', 'Production industrielle de métamatériaux capables de changer de forme, de rigidité ou de s''auto-réparer sous l''effet d''un signal électrique.'
FROM categories WHERE annee = '2036';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Premier pas sur Mars', 'Arrivée du premier équipage humain sur la planète rouge après un voyage de plusieurs mois.'
FROM categories WHERE annee = '2036';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Villes flottantes modulaires', 'Construction des premiers quartiers urbains flottants autonomes pour adapter les littoraux à la montée des eaux.'
FROM categories WHERE annee = '2036';

-- 2037
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Stockage de données sur ADN', 'Les grands centres d''archives mondiaux utilisent l''ADN synthétique pour conserver d''immenses volumes de données pendant des millénaires.'
FROM categories WHERE annee = '2037';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Supraconducteurs à haute température', 'Découverte de matériaux conduisant l''électricité sans aucune perte à température ambiante, révolutionnant les réseaux électriques.'
FROM categories WHERE annee = '2037';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Statut de réfugié climatique', 'Reconnaissance juridique internationale accordant une protection et des droits d''accueil aux populations déplacées par le climat.'
FROM categories WHERE annee = '2037';

-- 2038
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Internet quantique', 'Déploiement d''un réseau mondial de communication par satellite inviolable grâce aux lois de la physique quantique.'
FROM categories WHERE annee = '2038';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Traitement curatif d''Alzheimer', 'Nouvelles thérapies combinant immunothérapie et régénération neuronale permettant de stopper et réparer les maladies neurodégénératives.'
FROM categories WHERE annee = '2038';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Bug de l''an 2038', 'Mise à niveau critique des systèmes informatiques mondiaux 32 bits arrivant à saturation de leur horloge interne.'
FROM categories WHERE annee = '2038';

-- 2039
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Usines orbitales', 'Production industrielle en microgravité de fibres optiques ultra-pures, d''alliages métalliques inédits et de cristaux pharmaceutiques.'
FROM categories WHERE annee = '2039';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Ondes gravitationnelles primordiales', 'Détection des échos directs des tout premiers instants du Big Bang, confirmant la théorie de l''inflation cosmique.'
FROM categories WHERE annee = '2039';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Pic démographique mondial', 'La population mondiale atteint son maximum historique (autour de 9,5 à 10 milliards d''habitants) avant d''amorcer un lent déclin.'
FROM categories WHERE annee = '2039';

-- 2040
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Agriculture cellulaire et verticale', 'La viande cultivée en laboratoire et les fermes verticales urbaines représentent près d''un tiers de la production mondiale de protéines.'
FROM categories WHERE annee = '2040';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Forage dans le manteau terrestre', 'Premiers prélèvements directs de roches situées sous la croûte terrestre, offrant une source d''énergie géothermique quasi illimitée.'
FROM categories WHERE annee = '2040';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Gouvernance des ressources spatiales', 'Accord international encadrant l''exploitation minière de la Lune et des astéroïdes riches en métaux rares.'
FROM categories WHERE annee = '2040';

-- 2041
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Exosquelettes souples intégrés', 'Vêtements robotisés légers assistant les mouvements quotidiens des personnes âgées et des travailleurs physiques.'
FROM categories WHERE annee = '2041';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Jumeau Numérique de la Terre', 'Simulation informatique en temps réel de l''atmosphère, des océans et de la biosphère permettant de prévoir avec précision les crises climatiques.'
FROM categories WHERE annee = '2041';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Reforestation par drones', 'Essaims de drones autonomes plantant des milliards d''arbres adaptés au climat dans les zones dégradées.'
FROM categories WHERE annee = '2041';

-- 2042
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Lancement spatial électromagnétique', 'Mise en service de catapultes électromagnétiques géantes et de systèmes d''ascenseurs spatiaux lunaires pour expédier des charges en orbite sans carburant.'
FROM categories WHERE annee = '2042';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Compréhension de la matière noire', 'Les nouveaux collisionneurs de particules identifient enfin la nature de la matière invisible qui structure les galaxies.'
FROM categories WHERE annee = '2042';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Réforme globale des retraites', 'Refonte des modèles sociaux face à une espérance de vie en bonne santé dépassant fréquemment les 90 ans.'
FROM categories WHERE annee = '2042';

-- 2043
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Téléportation quantique intercontinentale', 'Transmission instantanée d''états quantiques complexes entre continents pour le calcul distribué ultra-rapide.'
FROM categories WHERE annee = '2043';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Biologie de synthèse anti-CO2', 'Micro-organismes et plantes modifiés capables d''absorber massivement le dioxyde de carbone atmosphérique et de le stocker durablement.'
FROM categories WHERE annee = '2043';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, '75 % d''électricité décarbonée', 'Franchissement d''un cap historique où les énergies renouvelables, le nucléaire et la fusion dominent largement la production électrique mondiale.'
FROM categories WHERE annee = '2043';

-- 2044
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Nanorobots médicaux', 'Micro-dispositifs injectables circulant dans le système sanguin pour détecter et détruire les cellules cancéreuses avant la formation de tumeurs.'
FROM categories WHERE annee = '2044';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Récoltes autonomes sur Mars', 'Premières serres automatisées produisant de la nourriture fraîche sous dômes sur le sol martien.'
FROM categories WHERE annee = '2044';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Mégapoles-États autonomes', 'Les plus grandes métropoles mondiales acquièrent une autonomie politique et énergétique accrue pour gérer leurs propres ressources climatiques.'
FROM categories WHERE annee = '2044';

-- 2045
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Convergence IA - Robotique - Biotech', 'Fusion complète de ces trois domaines dans l''industrie, permettant de concevoir et fabriquer des produits biologiques ou mécaniques à la demande.'
FROM categories WHERE annee = '2045';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Cartographie complète des fonds marins', 'Achèvement de la cartographie haute résolution des océans terrestres, révélant des milliers d''espèces inconnues.'
FROM categories WHERE annee = '2045';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Sommet mondial sur le transhumanisme', 'Conférence internationale fixant les limites éthiques de l''augmentation génétique et cybernétique de l''être humain.'
FROM categories WHERE annee = '2045';

-- 2046
INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Propulsion nucléaire à fusion spatiale', 'Premiers tests de vaisseaux équipés de moteurs à fusion capables de diviser par quatre le temps de trajet vers les planètes externes.'
FROM categories WHERE annee = '2046';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Projet Starshot vers Alpha du Centaure', 'Lancement d''une flotte de nanosondes propulsées par laser à 20 % de la vitesse de la lumière vers l''étoile voisine.'
FROM categories WHERE annee = '2046';

INSERT INTO articles (categorie_id, titre, description)
SELECT id, 'Refonte de la gouvernance mondiale', 'Un siècle après la création de l''ONU, réforme majeure des institutions internationales pour intégrer les enjeux spatiaux, climatiques et technologiques.'
FROM categories WHERE annee = '2046';