# All words on the website, in English and French.
# Edit text here, then run:  python3 build.py
#
# French typography: write ordinary spaces before : ; ! ? and inside « ». The function
# french_spacing() at the bottom of this file turns them into non-breaking spaces, so a
# colon or a question mark never starts a new line on its own.

PROFESSIONALS = {
    "en": ["Pharmacists", "Physicians", "Nurses", "Dentists", "Midwives", "Physiotherapists",
           "Medical laboratory professionals", "Mental health professionals", "Public health professionals",
           "Nutritionists and dietitians", "Optometrists", "Medical imaging professionals",
           "Occupational therapists", "Emergency care professionals"],
    "fr": ["Pharmaciens", "Médecins", "Infirmiers et infirmières", "Chirurgiens-dentistes", "Sages-femmes",
           "Kinésithérapeutes", "Professionnels des laboratoires médicaux", "Professionnels de la santé mentale",
           "Professionnels de la santé publique", "Nutritionnistes et diététiciens", "Optométristes",
           "Professionnels de l’imagerie médicale", "Ergothérapeutes", "Professionnels des soins d’urgence"],
}
STUDENTS = {
    "en": ["Pharmacy students", "Medical students", "Nursing students", "Dental students",
           "Midwifery students", "Physiotherapy students", "Medical laboratory science students",
           "Nutrition and dietetics students", "Public health students", "Pre-med students"],
    "fr": ["Étudiants en pharmacie", "Étudiants en médecine", "Étudiants en soins infirmiers",
           "Étudiants en médecine dentaire", "Étudiants sages-femmes", "Étudiants en kinésithérapie",
           "Étudiants en techniques de laboratoire médical", "Étudiants en nutrition et diététique",
           "Étudiants en santé publique", "Étudiants en année préparatoire de médecine"],
}
INSTITUTIONS = {
    "en": ["Pharmacies", "Pharmaceutical depots", "Hospitals", "Clinics and health centers",
           "Medical laboratories", "Diagnostic and imaging centers", "Medical practices", "Dental clinics",
           "Rehabilitation centers", "Mental health centers", "Maternity centers", "Dialysis centers",
           "Blood banks", "Public health organizations and health NGOs"],
    "fr": ["Pharmacies", "Dépôts pharmaceutiques", "Hôpitaux", "Cliniques et centres de santé",
           "Laboratoires d’analyses médicales", "Centres de diagnostic et d’imagerie", "Cabinets médicaux",
           "Cabinets dentaires", "Centres de rééducation", "Centres de santé mentale", "Maternités",
           "Centres de dialyse", "Banques de sang", "Organisations de santé publique et ONG de santé"],
}

T = {
"en": {
    "html_lang": "en",
    "title": "Elikianet | Access to medicines and a professional network for healthcare",
    "description": "Elikianet helps people find the medicines they need at pharmacies near them, and brings healthcare professionals, students and institutions together on one professional network. Available in DR Congo and the United States.",
    "og_locale": "en_US",
    "nav": [("mission", "Mission"), ("pharmacies", "Pharmacies"), ("network", "Network"), ("nameit", "Name It!"), ("ecopharm", "EcoPharm"), ("elisa", "EliSA"), ("who", "Who it’s for"), ("team", "Team"), ("contact", "Contact")],
    "open_app": "Open Elikianet",
    "lang_other_label": "Français",
    "skip": "Skip to content",
    "logo_alt": "Elikianet logo",
    "nameit_logo_alt": "Name It! logo",
    "aria_language": "Language",
    "aria_main_nav": "Main menu",
    "aria_legal": "Legal",

    "hero_eyebrow": "Access to medicines",
    "hero_title": "Medicine within reach.",
    "hero_lead": "Elikianet helps people find the medicines they need at pharmacies near them, and brings healthcare professionals, students and institutions together on one professional network.",
    "hero_cta": "Join Elikianet",
    "hero_cta2": "What we do",
    "hero_caption": "The Elikianet sign-in screen as it looks today.",

    "mission_eyebrow": "Our mission",
    "mission_title": "Better healthcare starts with better connections.",
    "mission_body": "Finding a medicine, growing a pharmacy business, connecting with colleagues or building a career in healthcare should not be complicated. Elikianet brings patients, pharmacies, healthcare professionals, institutions and students together in a single healthcare community.",
    "name_title": "Why “Elikianet”?",
    "name_body": "Elikia means “hope” in Lingala. Elikianet is about opening doors, creating opportunities and making medicines and healthcare more accessible to everyone, everywhere.",
    "tagline": "Your health. Your profession. Your community. One network.",
    "mission_note": "Elikianet is not a clinic. We do not offer consultations, diagnosis or treatment. Our focus is access to medicines and the professional community that makes it possible.",

    "ph_eyebrow": "For pharmacies and the people they serve",
    "ph_title": "Find the medicine. Find the pharmacy that has it.",
    "ph_items": [
        ("Search across pharmacies", "Look up one or more medicines and see which verified pharmacies have them in stock."),
        ("Reserve and pick up", "Send a reservation request to the pharmacy, then collect your medicine as soon as it is ready."),
        ("A workspace for pharmacies", "In PharmacySpace, pharmacies manage their stock, sales, online orders and messages, all built around one simple checkout screen."),
        ("Work as a team", "Pharmacy owners can invite their staff and choose which sections each person can use."),
    ],
    "ph_caption": "The PharmacySpace checkout on a phone, during a sale. Demo pharmacy and figures.",
    "dir_title": "Where we are headed",
    "dir_body": "We are building the connections that access to medicines depends on: between pharmacies and patients, between pharmacies themselves, between pharmacies and pharmaceutical depots, between pharmacies and hospitals, and between hospitals. When a medicine runs out in one place, the system should know where else to find it.",

    "net_eyebrow": "Professional network",
    "net_title": "A professional network for everyone in healthcare.",
    "net_lead": "Elikianet is where healthcare professionals, students and institutions meet, share their work and learn from one another, each in their own language.",
    "net_items": [
        ("Profiles and verification", "Professionals and institutions introduce themselves on their profiles. Verified accounts carry a badge, so you always know who you are talking to."),
        ("Feed, clips and Pages", "Share posts, photos and short videos. Hospitals, schools and organizations can run their own Pages."),
        ("Messages", "Talk directly with colleagues, pharmacies and institutions."),
        ("Your language", "Elikianet is available in 27 languages, including 15 African languages: Swahili, Lingala, Amharic, Somali, Hausa, Yoruba, Igbo, Oromo, Tigrinya, Kinyarwanda, Kirundi, Malagasy, Zulu, Xhosa and Afrikaans. The other twelve are English, French, Arabic, Spanish, Portuguese, German, Italian, Dutch, Polish, Romanian, Turkish and Persian, with Spanish and Portuguese each in two regional versions. More African languages are on the way."),
    ],
    "pages_title": "Pages anyone can visit",
    "pages_body": "Organizations, schools and projects run their own Pages. Pages are public: anyone can open one and look around, even without an account.",
    "net_cap1": "The official Elikianet Page.",
    "net_cap2": "The Name It! Page, home of our learning game.",
    "visit_elikianet": "Visit the Elikianet Page",
    "visit_nameit": "Visit the Name It! Page",

    "learn_eyebrow": "Learning",
    "learn_title": "Built for students, too.",
    "nameit_tag": "See it. Know it. Name it.",
    "nameit_body": "Name It! is our learning game for students in the healthcare field. A bone lights up, a drug structure appears, a mechanism waits for its name: you name it. Anatomy is explored in 2D and 3D, from the skeleton, muscles and nervous system to the heart, the organs and the senses. Pharmacology covers the main drug classes and how they work, across seven body systems. Then race your classmates in friendly competitions.",
    "nameit_points": ["299 modules to play today: 51 in anatomy, 247 in pharmacology and a first one in immunology", "Coming next: more immunology, then biochemistry, histology, pathology, microbiology, embryology and physiology", "Learn in five steps: discover, copy, follow the hints, recall, then test yourself", "Answer by typing, by choosing from a list or out loud", "Free races with friends and classmates, with live rankings"],
    "nameit_caption": "Name It! in action, recorded inside Elikianet.",
    "video_note": "Video · 39 seconds · 1.8 MB",
    "tap_sound": "Tap for sound",
    "tap_silence": "Tap to mute",
    "learn_items": [
        ("Medicine sheets in your language", "Read medicine information sheets in the language you understand best."),
    ],

    "eco_eyebrow": "Our initiatives",
    "eco_status": "In development",
    "eco_title": "Elikianet EcoPharm",
    "eco_sub": "Responsible medicine management",
    "eco_body": "Expired and unused medicines are an often-overlooked environmental and public health problem around the world. EcoPharm is an Elikianet initiative that puts our pharmacy, professional and learning tools to work for two goals: preventing avoidable medicine waste and ensuring that unusable medicines are disposed of safely, through authorized channels.",
    "eco_items": [
        ("Prevent waste", "Expiry tracking and alerts help pharmacies and health facilities use their stock before it expires."),
        ("Track disposal", "A simple digital register for declaring unusable medicines and following them all the way to authorized destruction."),
        ("Educate", "Training for pharmacy staff and students, and clear guidance for the public on how to dispose of medicines safely."),
        ("Connect", "Bringing pharmacies, health institutions and authorized partners together around a single, transparent process."),
    ],
    "eco_note": "EcoPharm is designed to adapt to local regulations, so it can work across different health systems.",

    "elisa_eyebrow": "Student ambassadors",
    "elisa_status": "Being founded",
    "elisa_full": "Elikianet Student Ambassador",
    "elisa_logo_alt": "EliSA logo",
    "elisa_slogan": "Together, for healthcare accessible to all.",
    "elisa_body": "EliSA brings together students from every healthcare field, from pharmacy and medicine to nursing and public health. Alongside experienced professionals, ambassadors learn to lead, gain experience in the field and take health information and prevention to their communities, while preparing for their own careers.",
    "elisa_points": [
        "Mentoring by healthcare professionals, and a network that spans every discipline",
        "Health information and prevention campaigns in local communities",
        "Digital skills workshops for students, pharmacies, health facilities and communities",
        "Training in leadership, communication and project management, and a closer look at healthcare careers",
    ],
    "elisa_where": "The University of Texas at Dallas is leading the way as EliSA’s first chapter. More will follow, starting with universities in DR Congo.",
    "elisa_pillars": [
        ("Connect", "Build connections and share opportunities with students and professionals in every healthcare field."),
        ("Learn", "Grow in knowledge and professional skills, with mentors who have walked the path before you."),
        ("Serve", "Support healthier communities through prevention, reliable health information and digital inclusion."),
        ("Inspire", "Encourage change and lasting impact, and help shape the next generation of healthcare leaders."),
    ],
    "elisa_caption": "The EliSA T-shirt in white and navy, with the four pillars printed on the back.",
    "elisa_image_alt": "Two students wearing white EliSA T-shirts, the front with the EliSA logo and the back with the slogan “Together, for healthcare accessible to all.” and the four pillars, shown beside the white and navy editions.",
    "elisa_note": "EliSA is an independent, non-profit student association, founded with Elikianet’s support. Taking part never requires an Elikianet account or any purchase, and ambassadors always act within the limits of their training, under the supervision of qualified professionals.",

    "who_eyebrow": "Who it’s for",
    "who_title": "One network for every part of healthcare.",
    "who_everyone": "Everyone",
    "who_everyone_body": "Anyone looking for a medicine can create a standard account to search pharmacies and follow the healthcare professionals and institutions they trust.",
    "who_pro": "Healthcare professionals",
    "who_stu": "Students",
    "who_inst": "Institutions",

    "where_eyebrow": "Where we are",
    "where_title": "Available today in two countries.",
    "where_rows": [
        ("DR Congo", "Full platform"), ("United States", "Professional network and Name It!"),
    ],

    "team_eyebrow": "Team",
    "team_title": "The people behind Elikianet.",
    "team": [
        ("Grady Mukubwa", "Founder", "Pharmacist trained at the University of Kinshasa, where he is a junior lecturer in the Faculty of Pharmaceutical Sciences. A PhD student in Biomedical Engineering at the University of Texas at Dallas, he uses microfluidic technologies to study emerging RNA viruses and to improve the diagnosis of sepsis."),
        ("Eunice Ngomba", "Local Implementation Manager, Kinshasa", "Physicist trained at the University of Kinshasa. She leads the rollout of Elikianet in DR Congo, working with pharmacies, healthcare professionals and institutions."),
        ("Sreyashi Elluri", "EliSA Officer, UT Dallas, and Name It! Lead", "Senior at the University of Texas at Dallas majoring in Biomedical Engineering with a pre-medicine focus. Her research focuses on microfluidics and organic chemistry. She leads the UT Dallas EliSA chapter and is in charge of the Name It! program."),
    ],
    "credentials": {"Grady Mukubwa": "Licensed pharmacist · Registered with the CNOP, no.\u00a02418/18"},

    "on_linkedin": "on LinkedIn", "on_elikianet": "on Elikianet",
    "contact_eyebrow": "Contact",
    "contact_title": "Get in touch.",
    "contacts": [("General support", "support@elikianet.com"), ("Grady Mukubwa, Founder", "grady.mukubwa@elikianet.com"), ("Eunice Ngomba, Kinshasa", "ngombaeunice2019@gmail.com")],
    "copy": "Copy", "copied": "Copied",
    "qr_title": "Scan to open Elikianet",
    "qr_body": "Point your phone’s camera at the code.",
    "social_title": "Follow us",
    "social_soon": "Coming soon",
    "insta_title": "From our Instagram",
    "insta_body": "Our latest Instagram posts will appear here once the account is live.",

    "footer_tag": "Medicine within reach.",
    "privacy": "Privacy", "terms": "Terms of use",
    "rights": "All rights reserved.",
},

"fr": {
    "html_lang": "fr",
    "title": "Elikianet | Accès aux médicaments et réseau professionnel de la santé",
    "description": "Elikianet aide chacun à trouver les médicaments dont il a besoin dans les pharmacies proches de chez lui, et réunit professionnels de santé, étudiants et établissements au sein d’un même réseau professionnel. Disponible en RD Congo et aux États-Unis.",
    "og_locale": "fr_FR",
    "nav": [("mission", "Mission"), ("pharmacies", "Pharmacies"), ("network", "Réseau"), ("nameit", "Name It!"), ("ecopharm", "EcoPharm"), ("elisa", "EliSA"), ("who", "Pour qui ?"), ("team", "Équipe"), ("contact", "Contact")],
    "open_app": "Ouvrir Elikianet",
    "lang_other_label": "English",
    "skip": "Aller au contenu",
    "logo_alt": "Logo d’Elikianet",
    "nameit_logo_alt": "Logo de Name It!",
    "aria_language": "Langue",
    "aria_main_nav": "Menu principal",
    "aria_legal": "Mentions légales",

    "hero_eyebrow": "Accès aux médicaments",
    "hero_title": "Le médicament à portée de main.",
    "hero_lead": "Elikianet aide chacun à trouver les médicaments dont il a besoin dans les pharmacies proches de chez lui, et réunit professionnels de santé, étudiants et établissements au sein d’un même réseau professionnel.",
    "hero_cta": "Rejoindre Elikianet",
    "hero_cta2": "Découvrir nos services",
    "hero_caption": "L’écran de connexion d’Elikianet, tel qu’il se présente aujourd’hui.",

    "mission_eyebrow": "Notre mission",
    "mission_title": "De meilleurs soins commencent par de meilleurs liens.",
    "mission_body": "Trouver un médicament, faire prospérer sa pharmacie, échanger avec ses collègues ou bâtir sa carrière dans le domaine de la santé ne devrait pas être compliqué. Elikianet réunit patients, pharmacies, professionnels de santé, établissements et étudiants au sein d’une même communauté.",
    "name_title": "Pourquoi « Elikianet » ?",
    "name_body": "En lingala, elikia signifie « espoir ». Elikianet a pour vocation d’ouvrir des portes, d’offrir de nouvelles perspectives et de rendre les médicaments et les soins plus accessibles à tous, partout.",
    "tagline": "Votre santé. Votre métier. Votre communauté. Un seul réseau.",
    "mission_note": "Elikianet n’est pas une clinique : nous ne proposons ni consultation, ni diagnostic, ni traitement. Nous nous consacrons à l’accès aux médicaments et à la communauté professionnelle qui le rend possible.",

    "ph_eyebrow": "Pour les pharmacies et les personnes qu’elles servent",
    "ph_title": "Trouvez le médicament. Trouvez la pharmacie qui l’a en stock.",
    "ph_items": [
        ("Rechercher dans plusieurs pharmacies", "Recherchez un ou plusieurs médicaments et découvrez quelles pharmacies vérifiées les ont en stock."),
        ("Réserver, puis retirer", "Envoyez une demande de réservation à la pharmacie, puis venez chercher votre médicament dès qu’il est prêt."),
        ("Un espace de gestion pour la pharmacie", "Dans PharmacySpace, les pharmacies gèrent leur stock, leurs ventes, leurs commandes en ligne et leurs messages, le tout organisé autour d’une caisse simple à utiliser."),
        ("Travailler en équipe", "Le propriétaire de la pharmacie peut inviter son personnel et choisir les rubriques auxquelles chacun a accès."),
    ],
    "ph_caption": "La caisse de PharmacySpace sur un téléphone, pendant une vente. Pharmacie et chiffres fictifs, à titre de démonstration.",
    "dir_title": "Notre cap",
    "dir_body": "Nous tissons les liens dont dépend l’accès aux médicaments : entre pharmacies et patients, entre pharmacies, entre pharmacies et dépôts pharmaceutiques, entre pharmacies et hôpitaux, et entre hôpitaux. Lorsqu’un médicament vient à manquer quelque part, le système doit savoir où le trouver ailleurs.",

    "net_eyebrow": "Réseau professionnel",
    "net_title": "Un réseau professionnel pour tous les acteurs de la santé.",
    "net_lead": "Sur Elikianet, professionnels de santé, étudiants et établissements se retrouvent, partagent leur travail et apprennent les uns des autres, chacun dans sa langue.",
    "net_items": [
        ("Profils et vérification", "Professionnels et établissements se présentent sur leur profil. Les comptes vérifiés portent un badge : vous savez ainsi toujours à qui vous vous adressez."),
        ("Fil d’actualité, clips et pages", "Partagez des publications, des photos et de courtes vidéos. Hôpitaux, écoles et organisations peuvent animer leur propre page."),
        ("Messagerie", "Échangez directement avec vos collègues, les pharmacies et les établissements."),
        ("Votre langue", "Elikianet est disponible en 27 langues, dont 15 langues africaines : swahili, lingala, amharique, somali, haoussa, yoruba, igbo, oromo, tigrigna, kinyarwanda, kirundi, malgache, zoulou, xhosa et afrikaans. Les douze autres sont l’anglais, le français, l’arabe, l’espagnol, le portugais, l’allemand, l’italien, le néerlandais, le polonais, le roumain, le turc et le persan ; l’espagnol et le portugais sont chacun proposés en deux variantes régionales. D’autres langues africaines suivront."),
    ],
    "pages_title": "Des pages ouvertes à tous",
    "pages_body": "Organisations, écoles et projets animent leur propre page. Les pages sont publiques : chacun peut les consulter, même sans compte.",
    "net_cap1": "La page officielle d’Elikianet.",
    "net_cap2": "La page Name It!, consacrée à notre jeu d’apprentissage.",
    "visit_elikianet": "Visiter la page d’Elikianet",
    "visit_nameit": "Visiter la page Name It!",

    "learn_eyebrow": "Apprentissage",
    "learn_title": "Conçu aussi pour les étudiants.",
    "nameit_tag": "Voir. Savoir. Nommer.",
    "nameit_body": "Name It! est notre jeu d’apprentissage destiné aux étudiants des filières de santé. Un os s’illumine, la structure d’un médicament apparaît, un mécanisme attend son nom : à vous de le nommer. L’anatomie s’explore en 2D et en 3D, du squelette, des muscles et du système nerveux jusqu’au cœur, aux organes et aux sens. La pharmacologie couvre les principales classes de médicaments et leur mode d’action, dans sept systèmes de l’organisme. Mesurez-vous ensuite à vos camarades lors de compétitions amicales.",
    "nameit_points": ["299 modules déjà jouables : 51 en anatomie, 247 en pharmacologie et un premier module en immunologie", "Prochainement : de nouveaux modules d’immunologie, puis la biochimie, l’histologie, la pathologie, la microbiologie, l’embryologie et la physiologie", "Apprendre en cinq étapes : découvrir, recopier, s’aider des indices, se souvenir, puis s’évaluer", "Répondre au clavier, en choisissant dans une liste ou à voix haute", "Des courses gratuites entre amis ou camarades de classe, avec classement en direct"],
    "nameit_caption": "Name It! en action, filmé dans Elikianet.",
    "video_note": "Vidéo · 39 secondes · 1,8 Mo",
    "tap_sound": "Activer le son",
    "tap_silence": "Couper le son",
    "learn_items": [
        ("Des fiches médicaments dans votre langue", "Consultez les fiches d’information sur les médicaments dans la langue que vous comprenez le mieux."),
    ],

    "eco_eyebrow": "Nos initiatives",
    "eco_status": "En cours de développement",
    "eco_title": "Elikianet EcoPharm",
    "eco_sub": "Pour une gestion responsable des médicaments",
    "eco_body": "Partout dans le monde, les médicaments périmés ou inutilisés posent un problème environnemental et sanitaire souvent négligé. Initiative d’Elikianet, EcoPharm met nos outils destinés aux pharmacies, aux professionnels et à l’apprentissage au service de deux objectifs : prévenir le gaspillage de médicaments et garantir que les médicaments inutilisables soient éliminés en toute sécurité, par des filières agréées.",
    "eco_items": [
        ("Prévenir le gaspillage", "Le suivi des dates de péremption et les alertes aident pharmacies et établissements de santé à utiliser leurs stocks avant qu’ils ne soient périmés."),
        ("Assurer la traçabilité", "Un registre numérique simple pour déclarer les médicaments inutilisables et suivre leur parcours jusqu’à leur destruction par une filière agréée."),
        ("Former", "Des formations pour le personnel de pharmacie et les étudiants, et des conseils clairs pour aider le grand public à éliminer ses médicaments en toute sécurité."),
        ("Fédérer", "Réunir pharmacies, établissements de santé et partenaires agréés autour d’un même processus transparent."),
    ],
    "eco_note": "EcoPharm est conçu pour s’adapter aux réglementations locales et fonctionner ainsi dans des systèmes de santé différents.",

    "elisa_eyebrow": "Étudiants ambassadeurs",
    "elisa_status": "En cours de création",
    "elisa_full": "Elikianet Student Ambassador",
    "elisa_logo_alt": "Logo d’EliSA",
    "elisa_slogan": "Ensemble, pour une santé accessible à tous.",
    "elisa_body": "EliSA rassemble des étudiants de toutes les filières de la santé : pharmacie, médecine, soins infirmiers, santé publique et bien d’autres. Aux côtés de professionnels expérimentés, les ambassadeurs développent leur sens du leadership, acquièrent une expérience de terrain et portent l’information sanitaire et la prévention au cœur de leurs communautés, tout en préparant leur avenir professionnel.",
    "elisa_points": [
        "Un mentorat assuré par des professionnels de santé et un réseau ouvert à toutes les disciplines",
        "Des campagnes d’information sanitaire et de prévention auprès des communautés",
        "Des ateliers de culture numérique destinés aux étudiants, aux pharmacies, aux structures sanitaires et aux communautés",
        "Une formation au leadership, à la communication et à la conduite de projets, ainsi qu’une découverte des métiers de la santé",
    ],
    "elisa_where": "L’Université du Texas à Dallas ouvre la voie avec la première antenne d’EliSA. D’autres suivront, à commencer par des universités de RD Congo.",
    "elisa_pillars": [
        ("Se connecter", "Créer des liens et partager des opportunités avec des étudiants et des professionnels de toutes les filières de la santé."),
        ("Apprendre", "Développer ses connaissances et ses compétences professionnelles, aujourd’hui pour demain, auprès de mentors expérimentés."),
        ("Servir", "Agir pour des communautés en meilleure santé grâce à la prévention, à une information fiable et à l’inclusion numérique."),
        ("Inspirer", "Encourager le changement et un impact durable, et contribuer à former la nouvelle génération de leaders de la santé."),
    ],
    "elisa_caption": "Le T-shirt EliSA en blanc et en bleu marine, avec les quatre piliers imprimés au dos.",
    "elisa_image_alt": "Deux étudiants portant le T-shirt blanc d’EliSA : le logo EliSA sur le devant, et au dos le slogan « Ensemble, pour une santé accessible à tous. » avec les quatre piliers, à côté des versions blanche et bleu marine.",
    "elisa_note": "EliSA est une association étudiante indépendante et sans but lucratif, créée avec le soutien d’Elikianet. La participation n’exige jamais de compte Elikianet ni aucun achat, et les ambassadeurs agissent toujours dans les limites de leur formation, sous l’encadrement de professionnels qualifiés.",

    "who_eyebrow": "Pour qui ?",
    "who_title": "Un seul réseau pour tous les acteurs de la santé.",
    "who_everyone": "Tout le monde",
    "who_everyone_body": "Toute personne à la recherche d’un médicament peut créer un compte standard pour effectuer des recherches auprès des pharmacies et suivre les professionnels et établissements de santé en qui elle a confiance.",
    "who_pro": "Professionnels de santé",
    "who_stu": "Étudiants",
    "who_inst": "Établissements",

    "where_eyebrow": "Où nous trouver",
    "where_title": "Déjà disponible dans deux pays.",
    "where_rows": [
        ("RD Congo", "Plateforme complète"), ("États-Unis", "Réseau professionnel et Name It!"),
    ],

    "team_eyebrow": "Équipe",
    "team_title": "Celles et ceux qui font Elikianet.",
    "team": [
        ("Grady Mukubwa", "Fondateur", "Pharmacien formé à l’Université de Kinshasa, où il est assistant à la Faculté des sciences pharmaceutiques. Doctorant en génie biomédical à l’Université du Texas à Dallas, il recourt aux technologies microfluidiques pour étudier les virus à ARN émergents et améliorer le diagnostic du sepsis."),
        ("Eunice Ngomba", "Responsable de la mise en œuvre locale, Kinshasa", "Physicienne formée à l’Université de Kinshasa, elle dirige le déploiement d’Elikianet en RD Congo auprès des pharmacies, des professionnels de santé et des établissements."),
        ("Sreyashi Elluri", "Responsable EliSA à UT Dallas et du programme Name It!", "Étudiante en dernière année de génie biomédical, avec une orientation prémédicale, à l’Université du Texas à Dallas. Ses recherches portent sur la microfluidique et la chimie organique. Elle dirige l’antenne EliSA de UT Dallas et a la charge du programme Name It!"),
    ],
    "credentials": {"Grady Mukubwa": "Pharmacien agréé · Inscrit au CNOP sous le n°\u00a02418/18"},

    "on_linkedin": "sur LinkedIn", "on_elikianet": "sur Elikianet",
    "contact_eyebrow": "Contact",
    "contact_title": "Écrivez-nous.",
    "contacts": [("Assistance générale", "support@elikianet.com"), ("Grady Mukubwa, fondateur", "grady.mukubwa@elikianet.com"), ("Eunice Ngomba, Kinshasa", "ngombaeunice2019@gmail.com")],
    "copy": "Copier", "copied": "Copié",
    "qr_title": "Scannez le code pour ouvrir Elikianet",
    "qr_body": "Dirigez l’appareil photo de votre téléphone vers le code.",
    "social_title": "Suivez-nous",
    "social_soon": "Bientôt disponible",
    "insta_title": "Notre actualité sur Instagram",
    "insta_body": "Nos dernières publications Instagram apparaîtront ici dès l’ouverture du compte.",

    "footer_tag": "Le médicament à portée de main.",
    "privacy": "Confidentialité", "terms": "Conditions d’utilisation",
    "rights": "Tous droits réservés.",
},
}


def french_spacing(x):
    """French typography: non-breaking space before : and inside « », narrow one before ; ! ?"""
    if isinstance(x, str):
        for a, b in ((" :", " :"), (" ;", " ;"), (" !", " !"), (" ?", " ?"),
                     ("« ", "« "), (" »", " »")):
            x = x.replace(a, b)
        return x
    if isinstance(x, (list, tuple)):
        return type(x)(french_spacing(v) for v in x)
    if isinstance(x, dict):
        return {k: french_spacing(v) for k, v in x.items()}
    return x


T["fr"] = french_spacing(T["fr"])
for _list in (PROFESSIONALS, STUDENTS, INSTITUTIONS):
    _list["fr"] = french_spacing(_list["fr"])
