#!/usr/bin/env python3
import hashlib
import json
import re
import unicodedata
from pathlib import Path


dataset = [
    {
        "id": "salutations-mucho-gusto",
        "meta": {
            "category": "Salutations et politesses",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Enchanté",
                    "usage": "Formule chaleureuse lorsqu'on rencontre quelqu'un pour la première fois.",
                    "exampleTarget": "Enchanté de faire votre connaissance.",
                    "exampleFr": "Enchanté de faire votre connaissance.",
                }
            ],
            "es": [
                {
                    "text": "Mucho gusto",
                    "usage": "Politesse standard pour saluer une nouvelle rencontre.",
                    "exampleTarget": "Mucho gusto, soy Clara.",
                    "exampleFr": "Enchanté, je suis Clara.",
                }
            ],
        },
    },
    {
        "id": "salutations-me-alegro",
        "meta": {
            "category": "Salutations et politesses",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Content de te voir",
                    "usage": "Exprime une joie sincère lors des retrouvailles.",
                    "exampleTarget": "Content de te voir ici ce soir.",
                    "exampleFr": "Content de te voir ici ce soir.",
                }
            ],
            "es": [
                {
                    "text": "Me alegro de verte",
                    "usage": "Exprime une joie amicale lorsqu'on retrouve quelqu'un.",
                    "exampleTarget": "Me alegro de verte de nuevo en Madrid.",
                    "exampleFr": "Content de te revoir à Madrid.",
                }
            ],
        },
    },
    {
        "id": "salutations-hasta-manana",
        "meta": {
            "category": "Salutations et politesses",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "À demain",
                    "usage": "Utilisé pour prendre congé quand on reverra la personne le lendemain.",
                    "exampleTarget": "À demain pour la réunion.",
                    "exampleFr": "À demain pour la réunion.",
                }
            ],
            "es": [
                {
                    "text": "Hasta mañana",
                    "usage": "Souhait pour se revoir le jour suivant.",
                    "exampleTarget": "Hasta mañana, no llegues tarde.",
                    "exampleFr": "À demain, ne sois pas en retard.",
                }
            ],
        },
    },
    {
        "id": "salutations-encantado",
        "meta": {
            "category": "Salutations et politesses",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Ravi",
                    "usage": "Equivalent poli d'« Enchanté », souvent dans un contexte formel.",
                    "exampleTarget": "Ravi de vous rencontrer enfin.",
                    "exampleFr": "Ravi de vous rencontrer enfin.",
                }
            ],
            "es": [
                {
                    "text": "Encantado",
                    "usage": "Formule polie pour marquer le plaisir de rencontrer quelqu'un.",
                    "exampleTarget": "Encantado de conocerle, señor Ruiz.",
                    "exampleFr": "Ravi de vous rencontrer, monsieur Ruiz.",
                }
            ],
        },
    },
    {
        "id": "exclamations-ten-cuidado",
        "meta": {
            "category": "Exclamations et réactions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Fais attention",
                    "usage": "Avertit quelqu'un d'un danger ou d'un risque immédiat.",
                    "exampleTarget": "Fais attention à la marche.",
                    "exampleFr": "Fais attention à la marche.",
                }
            ],
            "es": [
                {
                    "text": "¡Ten cuidado!",
                    "usage": "Alerte directe quand quelque chose peut mal se passer.",
                    "exampleTarget": "¡Ten cuidado con el coche!",
                    "exampleFr": "Fais attention à la voiture !",
                }
            ],
        },
    },
    {
        "id": "exclamations-guau",
        "meta": {
            "category": "Exclamations et réactions",
            "type": "expression",
            "register": "familier",
        },
        "terms": {
            "fr": [
                {
                    "text": "Waouh",
                    "usage": "Exprime la surprise ou l'admiration.",
                    "exampleTarget": "Waouh, cette vue est incroyable !",
                    "exampleFr": "Waouh, cette vue est incroyable !",
                }
            ],
            "es": [
                {
                    "text": "¡Guau!",
                    "usage": "Réaction spontanée face à quelque chose d'impressionnant.",
                    "exampleTarget": "¡Guau, qué concierto tan bueno!",
                    "exampleFr": "Waouh, quel superbe concert !",
                }
            ],
        },
    },
    {
        "id": "exclamations-vaya",
        "meta": {
            "category": "Exclamations et réactions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Mince",
                    "usage": "Exprime la déception ou un léger choc.",
                    "exampleTarget": "Mince, j'ai raté le train.",
                    "exampleFr": "Mince, j'ai raté le train.",
                },
                {
                    "text": "Eh bien",
                    "usage": "Souligne un étonnement mêlé de résignation.",
                    "exampleTarget": "Eh bien, il faudra tout recommencer.",
                    "exampleFr": "Eh bien, il faudra tout recommencer.",
                },
            ],
            "es": [
                {
                    "text": "¡Vaya!",
                    "usage": "Exclamée lorsqu'on est surpris, pour le meilleur ou le pire.",
                    "exampleTarget": "¡Vaya, olvidé las llaves otra vez!",
                    "exampleFr": "Mince, j'ai encore oublié les clés !",
                }
            ],
        },
    },
    {
        "id": "exclamations-dale",
        "meta": {
            "category": "Exclamations et réactions",
            "type": "expression",
            "register": "familier",
        },
        "terms": {
            "fr": [
                {
                    "text": "Vas-y",
                    "usage": "Encourage quelqu'un à agir immédiatement.",
                    "exampleTarget": "Vas-y, tente ta chance !",
                    "exampleFr": "Vas-y, tente ta chance !",
                }
            ],
            "es": [
                {
                    "text": "¡Dale!",
                    "usage": "Formule familière très utilisée en Amérique latine pour dire d'y aller.",
                    "exampleTarget": "¡Dale, empieza tú!",
                    "exampleFr": "Vas-y, commence !",
                }
            ],
        },
    },
    {
        "id": "exclamations-ojala",
        "meta": {
            "category": "Exclamations et réactions",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "J'aimerais pouvoir t'aider",
                    "usage": "Exprime un souhait sincère mais difficile à exaucer.",
                    "exampleTarget": "J'aimerais pouvoir t'aider davantage.",
                    "exampleFr": "J'aimerais pouvoir t'aider davantage.",
                }
            ],
            "es": [
                {
                    "text": "Ojalá pudiera ayudarte",
                    "usage": "Formule empathique lorsque l'on ne peut pas aider.",
                    "exampleTarget": "Ojalá pudiera ayudarte, pero no tengo tiempo hoy.",
                    "exampleFr": "J'aimerais pouvoir t'aider mais je n'ai pas le temps aujourd'hui.",
                }
            ],
        },
    },
    {
        "id": "verbes-ser",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Être (permanent)",
                    "usage": "Employé pour décrire une identité, une profession ou une caractéristique stable.",
                    "exampleTarget": "Paris est la capitale de la France.",
                    "exampleFr": "Paris est la capitale de la France.",
                }
            ],
            "es": [
                {
                    "text": "Ser",
                    "usage": "Verbe utilisé pour parler d'identité ou de caractéristiques durables.",
                    "exampleTarget": "María es ingeniera.",
                    "exampleFr": "María est ingénieure.",
                }
            ],
        },
    },
    {
        "id": "verbes-estar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Être (temporaire)",
                    "usage": "Décrit des états passagers comme l'humeur ou la localisation.",
                    "exampleTarget": "Je suis fatigué aujourd'hui.",
                    "exampleFr": "Je suis fatigué aujourd'hui.",
                }
            ],
            "es": [
                {
                    "text": "Estar",
                    "usage": "Verbe pour des états temporaires ou des positions.",
                    "exampleTarget": "Estamos en casa esta noche.",
                    "exampleFr": "Nous sommes à la maison ce soir.",
                }
            ],
        },
    },
    {
        "id": "verbes-ir",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Aller",
                    "usage": "Parle d'un déplacement ou d'un projet.",
                    "exampleTarget": "Nous allons au cinéma.",
                    "exampleFr": "Nous allons au cinéma.",
                }
            ],
            "es": [
                {
                    "text": "Ir",
                    "usage": "Utilisé pour toute forme de déplacement.",
                    "exampleTarget": "Voy al mercado cada sábado.",
                    "exampleFr": "Je vais au marché chaque samedi.",
                }
            ],
        },
    },
    {
        "id": "verbes-pedir",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
            "tags": ["double-sens"],
        },
        "terms": {
            "fr": [
                {
                    "text": "Demander",
                    "usage": "Exprime une requête ou une question polie.",
                    "exampleTarget": "Je vais demander un service à Léa.",
                    "exampleFr": "Je vais demander un service à Léa.",
                },
                {
                    "text": "Commander",
                    "usage": "Utilisé dans un contexte d'achat ou de restauration.",
                    "exampleTarget": "Nous allons commander deux pizzas.",
                    "exampleFr": "Nous allons commander deux pizzas.",
                },
            ],
            "es": [
                {
                    "text": "Pedir",
                    "usage": "Verbe polyvalent pour solliciter quelque chose ou commander.",
                    "exampleTarget": "Voy a pedir una sopa.",
                    "exampleFr": "Je vais commander une soupe.",
                }
            ],
        },
    },
    {
        "id": "verbes-colgar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Accrocher",
                    "usage": "Mettre un objet au mur ou sur un support.",
                    "exampleTarget": "J'accroche le tableau dans le salon.",
                    "exampleFr": "J'accroche le tableau dans le salon.",
                },
                {
                    "text": "Raccrocher",
                    "usage": "Finir un appel téléphonique.",
                    "exampleTarget": "Il a raccroché trop vite.",
                    "exampleFr": "Il a raccroché trop vite.",
                },
            ],
            "es": [
                {
                    "text": "Colgar",
                    "usage": "Peut signifier suspendre quelque chose ou mettre fin à un appel.",
                    "exampleTarget": "No cuelgues el cuadro tan alto.",
                    "exampleFr": "N'accroche pas le tableau si haut.",
                }
            ],
        },
    },
    {
        "id": "verbes-encontrar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Trouver",
                    "usage": "Découvrir ou localiser quelque chose.",
                    "exampleTarget": "J'ai enfin trouvé mes clés.",
                    "exampleFr": "J'ai enfin trouvé mes clés.",
                }
            ],
            "es": [
                {
                    "text": "Encontrar",
                    "usage": "Se dit quand on localise un objet ou une personne.",
                    "exampleTarget": "No encuentro mi cartera.",
                    "exampleFr": "Je ne trouve pas mon portefeuille.",
                }
            ],
        },
    },
    {
        "id": "verbes-despertar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Se réveiller",
                    "usage": "Moment où l'on sort du sommeil.",
                    "exampleTarget": "Je me réveille à six heures.",
                    "exampleFr": "Je me réveille à six heures.",
                }
            ],
            "es": [
                {
                    "text": "Despertar",
                    "usage": "Forme transitive ou intransitive pour sortir du sommeil.",
                    "exampleTarget": "Siempre despierto temprano.",
                    "exampleFr": "Je me réveille toujours tôt.",
                }
            ],
        },
    },
    {
        "id": "verbes-descansar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Se reposer",
                    "usage": "Faire une pause pour récupérer.",
                    "exampleTarget": "Je me repose après le sport.",
                    "exampleFr": "Je me repose après le sport.",
                }
            ],
            "es": [
                {
                    "text": "Descansar",
                    "usage": "Verbe courant pour parler de repos.",
                    "exampleTarget": "Necesito descansar un rato.",
                    "exampleFr": "J'ai besoin de me reposer un moment.",
                }
            ],
        },
    },
    {
        "id": "verbes-apagar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Éteindre",
                    "usage": "Mettre fin à l'alimentation d'un appareil ou d'une lumière.",
                    "exampleTarget": "Éteins la lampe quand tu pars.",
                    "exampleFr": "Éteins la lampe quand tu pars.",
                }
            ],
            "es": [
                {
                    "text": "Apagar",
                    "usage": "Couper la lumière, un appareil ou un feu.",
                    "exampleTarget": "Apaga el ordenador antes de irte.",
                    "exampleFr": "Éteins l'ordinateur avant de partir.",
                }
            ],
        },
    },
    {
        "id": "verbes-faltar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Manquer",
                    "usage": "Signifie l'absence de quelque chose ou de quelqu'un.",
                    "exampleTarget": "Il manque du sel dans la soupe.",
                    "exampleFr": "Il manque du sel dans la soupe.",
                }
            ],
            "es": [
                {
                    "text": "Faltar",
                    "usage": "Utilisé quand quelque chose fait défaut.",
                    "exampleTarget": "Nos falta tiempo para terminar.",
                    "exampleFr": "Il nous manque du temps pour finir.",
                }
            ],
        },
    },
    {
        "id": "verbes-poner",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Mettre",
                    "usage": "Poser quelque chose quelque part.",
                    "exampleTarget": "Mets ton sac ici.",
                    "exampleFr": "Mets ton sac ici.",
                }
            ],
            "es": [
                {
                    "text": "Poner",
                    "usage": "Très courant pour poser, placer ou mettre en marche.",
                    "exampleTarget": "Pon la mesa, por favor.",
                    "exampleFr": "Mets la table, s'il te plaît.",
                }
            ],
        },
    },
    {
        "id": "verbes-llevar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Porter",
                    "usage": "Se dit d'un vêtement ou d'un objet.",
                    "exampleTarget": "Elle porte une veste rouge.",
                    "exampleFr": "Elle porte une veste rouge.",
                },
                {
                    "text": "Emmener",
                    "usage": "Transporter quelqu'un ou quelque chose avec soi.",
                    "exampleTarget": "Je t'emmène à la gare.",
                    "exampleFr": "Je t'emmène à la gare.",
                },
            ],
            "es": [
                {
                    "text": "Llevar",
                    "usage": "Peut signifier porter sur soi ou transporter quelque chose.",
                    "exampleTarget": "Siempre llevo un cuaderno.",
                    "exampleFr": "Je porte toujours un carnet.",
                }
            ],
        },
    },
    {
        "id": "verbes-hacerse",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Devenir",
                    "usage": "Indique un changement d'état progressif.",
                    "exampleTarget": "Elle devient patiente avec l'expérience.",
                    "exampleFr": "Elle devient patiente avec l'expérience.",
                }
            ],
            "es": [
                {
                    "text": "Hacerse",
                    "usage": "Évoque une transformation souvent volontaire.",
                    "exampleTarget": "Se hizo médica después de mucho esfuerzo.",
                    "exampleFr": "Elle est devenue médecin après beaucoup d'efforts.",
                }
            ],
        },
    },
    {
        "id": "verbes-quedar",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Rester",
                    "usage": "Ne pas bouger de l'endroit où l'on est.",
                    "exampleTarget": "Je reste ici ce soir.",
                    "exampleFr": "Je reste ici ce soir.",
                },
                {
                    "text": "Se retrouver",
                    "usage": "Fixer un rendez-vous partagé.",
                    "exampleTarget": "On se retrouve devant le musée.",
                    "exampleFr": "On se retrouve devant le musée.",
                },
            ],
            "es": [
                {
                    "text": "Quedar",
                    "usage": "Peut signifier rester ou convenir d'un rendez-vous.",
                    "exampleTarget": "Quedamos en la plaza a las seis.",
                    "exampleFr": "On se retrouve sur la place à six heures.",
                }
            ],
        },
    },
    {
        "id": "verbes-parecer",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Sembler",
                    "usage": "Exprime une impression subjective.",
                    "exampleTarget": "Il semble fatigué ce matin.",
                    "exampleFr": "Il semble fatigué ce matin.",
                }
            ],
            "es": [
                {
                    "text": "Parecer",
                    "usage": "Verbe pour décrire une apparence ou une opinion.",
                    "exampleTarget": "Parece una buena idea.",
                    "exampleFr": "Cela semble une bonne idée.",
                }
            ],
        },
    },
    {
        "id": "verbes-lograr",
        "meta": {
            "category": "Verbes utiles",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Réussir à",
                    "usage": "Met en valeur un objectif atteint.",
                    "exampleTarget": "Elle réussit à finir le projet à l'heure.",
                    "exampleFr": "Elle réussit à finir le projet à l'heure.",
                }
            ],
            "es": [
                {
                    "text": "Lograr",
                    "usage": "Insiste sur l'effort qui permet d'atteindre un objectif.",
                    "exampleTarget": "Logré terminar el informe anoche.",
                    "exampleFr": "J'ai réussi à terminer le rapport hier soir.",
                },
                {
                    "text": "Conseguir",
                    "usage": "Synonyme courant de « lograr ».",
                    "exampleTarget": "Conseguimos entradas para el concierto.",
                    "exampleFr": "Nous avons réussi à obtenir des billets pour le concert.",
                },
            ],
        },
    },
    {
        "id": "addition-ademas",
        "meta": {
            "category": "Addition et renforcement",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "De plus",
                    "usage": "Introduit un argument supplémentaire.",
                    "exampleTarget": "De plus, le dossier est prêt.",
                    "exampleFr": "De plus, le dossier est prêt.",
                }
            ],
            "es": [
                {
                    "text": "Además",
                    "usage": "Ajoute une information supplémentaire.",
                    "exampleTarget": "Además, llegamos antes de lo previsto.",
                    "exampleFr": "De plus, nous sommes arrivés plus tôt que prévu.",
                }
            ],
        },
    },
    {
        "id": "addition-incluso",
        "meta": {
            "category": "Addition et renforcement",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Même",
                    "usage": "Renforce l'idée que quelque chose est surprenant.",
                    "exampleTarget": "Même les voisins sont venus aider.",
                    "exampleFr": "Même les voisins sont venus aider.",
                }
            ],
            "es": [
                {
                    "text": "Incluso",
                    "usage": "Souligne un élément inattendu.",
                    "exampleTarget": "Incluso los niños participaron.",
                    "exampleFr": "Même les enfants ont participé.",
                }
            ],
        },
    },
    {
        "id": "addition-es-mas",
        "meta": {
            "category": "Addition et renforcement",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Qui plus est",
                    "usage": "Renforce un argument déjà mentionné.",
                    "exampleTarget": "Qui plus est, tout est documenté.",
                    "exampleFr": "Qui plus est, tout est documenté.",
                }
            ],
            "es": [
                {
                    "text": "Es más",
                    "usage": "Permet d'appuyer encore plus sur le point précédent.",
                    "exampleTarget": "Es más, lo propuso el propio director.",
                    "exampleFr": "Qui plus est, c'est le directeur lui-même qui l'a proposé.",
                }
            ],
        },
    },
    {
        "id": "addition-asimismo",
        "meta": {
            "category": "Addition et renforcement",
            "type": "expression",
            "register": "soutenu",
        },
        "terms": {
            "fr": [
                {
                    "text": "De même",
                    "usage": "Employé dans un registre formel pour signaler une similitude.",
                    "exampleTarget": "De même, nous avons mis à jour le guide.",
                    "exampleFr": "De même, nous avons mis à jour le guide.",
                }
            ],
            "es": [
                {
                    "text": "Asimismo",
                    "usage": "Connecteur formel pour relier deux idées comparables.",
                    "exampleTarget": "Asimismo, se revisaron los presupuestos.",
                    "exampleFr": "De même, les budgets ont été revus.",
                }
            ],
        },
    },
    {
        "id": "addition-por-si-fuera-poco",
        "meta": {
            "category": "Addition et renforcement",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Comme si ce n'était pas suffisant",
                    "usage": "Quand on ajoute un fait qui aggrave la situation.",
                    "exampleTarget": "Comme si ce n'était pas suffisant, il pleuvait.",
                    "exampleFr": "Comme si ce n'était pas suffisant, il pleuvait.",
                }
            ],
            "es": [
                {
                    "text": "Por si fuera poco",
                    "usage": "Insiste sur une accumulation souvent négative.",
                    "exampleTarget": "Por si fuera poco, se fue la luz.",
                    "exampleFr": "Comme si ce n'était pas suffisant, l'électricité s'est coupée.",
                }
            ],
        },
    },
    {
        "id": "opposition-aunque",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Même si",
                    "usage": "Introduit une concession.",
                    "exampleTarget": "Même si tu es fatigué, viens dîner.",
                    "exampleFr": "Même si tu es fatigué, viens dîner.",
                }
            ],
            "es": [
                {
                    "text": "Aunque",
                    "usage": "Connecteur concessif très courant.",
                    "exampleTarget": "Aunque llueva, saldremos.",
                    "exampleFr": "Même s'il pleut, nous sortirons.",
                }
            ],
        },
    },
    {
        "id": "opposition-sin-embargo",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Cependant",
                    "usage": "Introduit un contraste avec la phrase précédente.",
                    "exampleTarget": "Il faisait froid, cependant nous avons nagé.",
                    "exampleFr": "Il faisait froid, cependant nous avons nagé.",
                }
            ],
            "es": [
                {
                    "text": "Sin embargo",
                    "usage": "Connecteur contrastif neutre.",
                    "exampleTarget": "Quería ir, sin embargo se quedó en casa.",
                    "exampleFr": "Il voulait y aller, cependant il est resté à la maison.",
                }
            ],
        },
    },
    {
        "id": "opposition-no-obstante",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "soutenu",
        },
        "terms": {
            "fr": [
                {
                    "text": "Toutefois",
                    "usage": "Style un peu plus soutenu pour marquer une nuance.",
                    "exampleTarget": "La décision est prise, toutefois nous resterons prudents.",
                    "exampleFr": "La décision est prise, toutefois nous resterons prudents.",
                }
            ],
            "es": [
                {
                    "text": "No obstante",
                    "usage": "Registre formel pour signaler une opposition.",
                    "exampleTarget": "Aceptó la propuesta, no obstante puso condiciones.",
                    "exampleFr": "Il a accepté la proposition, toutefois il a posé des conditions.",
                }
            ],
        },
    },
    {
        "id": "opposition-en-cambio",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "En revanche",
                    "usage": "Compare deux éléments opposés.",
                    "exampleTarget": "Il est discret, en revanche sa sœur parle beaucoup.",
                    "exampleFr": "Il est discret, en revanche sa sœur parle beaucoup.",
                }
            ],
            "es": [
                {
                    "text": "En cambio",
                    "usage": "Met en parallèle deux éléments contraires.",
                    "exampleTarget": "Ella ahorra, en cambio él gasta todo.",
                    "exampleFr": "Elle économise, en revanche il dépense tout.",
                }
            ],
        },
    },
    {
        "id": "opposition-aun-asi",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Malgré tout",
                    "usage": "Montre que l'action se fait malgré les obstacles.",
                    "exampleTarget": "Il était malade, malgré tout il est venu.",
                    "exampleFr": "Il était malade, malgré tout il est venu.",
                }
            ],
            "es": [
                {
                    "text": "Aun así",
                    "usage": "Souligne une concession après une opposition.",
                    "exampleTarget": "Estaba cansada y aun así siguió trabajando.",
                    "exampleFr": "Elle était fatiguée et malgré tout elle a continué à travailler.",
                }
            ],
        },
    },
    {
        "id": "opposition-por-el-contrario",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Au contraire",
                    "usage": "Sert à exprimer l'idée inverse.",
                    "exampleTarget": "Il n'est pas fâché, au contraire il est soulagé.",
                    "exampleFr": "Il n'est pas fâché, au contraire il est soulagé.",
                }
            ],
            "es": [
                {
                    "text": "Por el contrario",
                    "usage": "Présente une affirmation opposée.",
                    "exampleTarget": "No se enfadó; por el contrario, se alegró.",
                    "exampleFr": "Il ne s'est pas fâché ; au contraire, il s'est réjoui.",
                }
            ],
        },
    },
    {
        "id": "opposition-mientras-que",
        "meta": {
            "category": "Opposition / Contraste",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Tandis que",
                    "usage": "Permet de comparer deux actions simultanées opposées.",
                    "exampleTarget": "Il lit tandis qu'elle écoute de la musique.",
                    "exampleFr": "Il lit tandis qu'elle écoute de la musique.",
                }
            ],
            "es": [
                {
                    "text": "Mientras que",
                    "usage": "Met en contraste deux sujets.",
                    "exampleTarget": "Ella viaja, mientras que él se queda en casa.",
                    "exampleFr": "Elle voyage, tandis que lui reste à la maison.",
                }
            ],
        },
    },
    {
        "id": "cause-puesto-que",
        "meta": {
            "category": "Cause et justification",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Puisque",
                    "usage": "Introduit une raison évidente.",
                    "exampleTarget": "Puisque tu es là, aide-moi.",
                    "exampleFr": "Puisque tu es là, aide-moi.",
                }
            ],
            "es": [
                {
                    "text": "Puesto que",
                    "usage": "Relie une conséquence à une raison déjà connue.",
                    "exampleTarget": "Puesto que llueve, cancelamos el picnic.",
                    "exampleFr": "Puisqu'il pleut, nous annulons le pique-nique.",
                },
                {
                    "text": "Ya que",
                    "usage": "Synonyme courant employé à l'oral.",
                    "exampleTarget": "Ya que estás libre, ven conmigo.",
                    "exampleFr": "Puisque tu es libre, viens avec moi.",
                },
            ],
        },
    },
    {
        "id": "cause-debido-a",
        "meta": {
            "category": "Cause et justification",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "À cause de",
                    "usage": "Met en avant une raison généralement neutre ou négative.",
                    "exampleTarget": "Nous sommes partis à cause de la pluie.",
                    "exampleFr": "Nous sommes partis à cause de la pluie.",
                }
            ],
            "es": [
                {
                    "text": "Debido a",
                    "usage": "Souligne la relation directe entre la cause et l'effet.",
                    "exampleTarget": "Debido a la nieve, cerraron la carretera.",
                    "exampleFr": "À cause de la neige, ils ont fermé la route.",
                }
            ],
        },
    },
    {
        "id": "cause-gracias-a",
        "meta": {
            "category": "Cause et justification",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Grâce à",
                    "usage": "Souligne une cause positive.",
                    "exampleTarget": "Grâce à toi, nous avons réussi.",
                    "exampleFr": "Grâce à toi, nous avons réussi.",
                }
            ],
            "es": [
                {
                    "text": "Gracias a",
                    "usage": "Introduit une cause positive ou bénéfique.",
                    "exampleTarget": "Gracias a su consejo, mejoré.",
                    "exampleFr": "Grâce à son conseil, je me suis amélioré.",
                }
            ],
        },
    },
    {
        "id": "cause-por-culpa-de",
        "meta": {
            "category": "Cause et justification",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "À cause de (négatif)",
                    "usage": "Accentue la responsabilité de quelqu'un ou quelque chose.",
                    "exampleTarget": "On a été en retard à cause de l'accident.",
                    "exampleFr": "On a été en retard à cause de l'accident.",
                }
            ],
            "es": [
                {
                    "text": "Por culpa de",
                    "usage": "Met l'accent sur la faute ou la responsabilité.",
                    "exampleTarget": "Llegamos tarde por culpa del tráfico.",
                    "exampleFr": "Nous sommes arrivés en retard à cause du trafic.",
                }
            ],
        },
    },
    {
        "id": "consequence-entonces",
        "meta": {
            "category": "Conséquence et conclusion",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Donc",
                    "usage": "Fait le lien entre une cause et sa conséquence.",
                    "exampleTarget": "Il pleut, donc on reste à la maison.",
                    "exampleFr": "Il pleut, donc on reste à la maison.",
                }
            ],
            "es": [
                {
                    "text": "Entonces",
                    "usage": "Connecteur très courant pour introduire une conclusion immédiate.",
                    "exampleTarget": "Hace frío, entonces lleva abrigo.",
                    "exampleFr": "Il fait froid, donc prends un manteau.",
                }
            ],
        },
    },
    {
        "id": "consequence-por-eso",
        "meta": {
            "category": "Conséquence et conclusion",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "C'est pourquoi",
                    "usage": "Introduit une conclusion logique.",
                    "exampleTarget": "C'est pourquoi nous avons changé de plan.",
                    "exampleFr": "C'est pourquoi nous avons changé de plan.",
                }
            ],
            "es": [
                {
                    "text": "Por eso",
                    "usage": "Souligne la cause d'une décision.",
                    "exampleTarget": "Llegamos tarde, por eso tomamos un taxi.",
                    "exampleFr": "Nous étions en retard, c'est pourquoi nous avons pris un taxi.",
                }
            ],
        },
    },
    {
        "id": "consequence-por-lo-tanto",
        "meta": {
            "category": "Conséquence et conclusion",
            "type": "expression",
            "register": "soutenu",
        },
        "terms": {
            "fr": [
                {
                    "text": "Par conséquent",
                    "usage": "Connexion formelle entre cause et effet.",
                    "exampleTarget": "Les chiffres baissent, par conséquent nous adaptons la stratégie.",
                    "exampleFr": "Les chiffres baissent, par conséquent nous adaptons la stratégie.",
                }
            ],
            "es": [
                {
                    "text": "Por lo tanto",
                    "usage": "Formule plus formelle pour introduire une conclusion.",
                    "exampleTarget": "Se agotó el presupuesto, por lo tanto suspendemos el proyecto.",
                    "exampleFr": "Le budget est épuisé, par conséquent nous suspendons le projet.",
                }
            ],
        },
    },
    {
        "id": "consequence-asi-que",
        "meta": {
            "category": "Conséquence et conclusion",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Donc",
                    "usage": "Formule familière pour annoncer la conséquence immédiate.",
                    "exampleTarget": "Il est tard, donc on file.",
                    "exampleFr": "Il est tard, donc on file.",
                }
            ],
            "es": [
                {
                    "text": "Así que",
                    "usage": "Connecteur très utilisé à l'oral pour enchaîner sur un résultat.",
                    "exampleTarget": "Perdimos el bus, así que caminamos.",
                    "exampleFr": "Nous avons raté le bus, donc nous avons marché.",
                }
            ],
        },
    },
    {
        "id": "consequence-de-ahi-que",
        "meta": {
            "category": "Conséquence et conclusion",
            "type": "expression",
            "register": "soutenu",
        },
        "terms": {
            "fr": [
                {
                    "text": "D'où le fait que",
                    "usage": "Souligne un lien de cause un peu plus élaboré.",
                    "exampleTarget": "Il a beaucoup étudié, d'où le fait qu'il ait réussi.",
                    "exampleFr": "Il a beaucoup étudié, d'où le fait qu'il ait réussi.",
                }
            ],
            "es": [
                {
                    "text": "De ahí que",
                    "usage": "Formule soutenue pour marquer la conséquence.",
                    "exampleTarget": "Trabajó meses, de ahí que lograra el premio.",
                    "exampleFr": "Il a travaillé des mois, d'où le fait qu'il ait obtenu le prix.",
                }
            ],
        },
    },
    {
        "id": "consequence-de-hecho",
        "meta": {
            "category": "Conséquence et conclusion",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "En fait",
                    "usage": "Précise ou corrige une information.",
                    "exampleTarget": "En fait, nous partons demain.",
                    "exampleFr": "En fait, nous partons demain.",
                }
            ],
            "es": [
                {
                    "text": "De hecho",
                    "usage": "Permet d'apporter une précision ou une correction.",
                    "exampleTarget": "Pensé que no vendrías; de hecho llegaste temprano.",
                    "exampleFr": "Je pensais que tu ne viendrais pas ; en fait tu es arrivé tôt.",
                }
            ],
        },
    },
    {
        "id": "nuance-me-parece",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Il me semble que",
                    "usage": "Introduit un avis personnel nuancé.",
                    "exampleTarget": "Il me semble que ce plan est solide.",
                    "exampleFr": "Il me semble que ce plan est solide.",
                }
            ],
            "es": [
                {
                    "text": "Me parece que",
                    "usage": "Formule classique pour donner son opinion poliment.",
                    "exampleTarget": "Me parece que deberíamos esperar.",
                    "exampleFr": "Il me semble que nous devrions attendre.",
                }
            ],
        },
    },
    {
        "id": "nuance-en-mi-opinion",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "À mon avis",
                    "usage": "Présente clairement un point de vue personnel.",
                    "exampleTarget": "À mon avis, il faut simplifier le texte.",
                    "exampleFr": "À mon avis, il faut simplifier le texte.",
                }
            ],
            "es": [
                {
                    "text": "En mi opinión",
                    "usage": "Introduit une position personnelle tout en restant poli.",
                    "exampleTarget": "En mi opinión, debemos cambiar la fecha.",
                    "exampleFr": "À mon avis, nous devons changer la date.",
                },
                {
                    "text": "Desde mi punto de vista",
                    "usage": "Met en avant sa perspective propre.",
                    "exampleTarget": "Desde mi punto de vista, falta información.",
                    "exampleFr": "De mon point de vue, il manque des informations.",
                },
            ],
        },
    },
    {
        "id": "nuance-a-decir-verdad",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "À vrai dire",
                    "usage": "Permet de nuancer ou de corriger un propos.",
                    "exampleTarget": "À vrai dire, je m'attendais à autre chose.",
                    "exampleFr": "À vrai dire, je m'attendais à autre chose.",
                }
            ],
            "es": [
                {
                    "text": "A decir verdad",
                    "usage": "Prépare une confession ou une correction honnête.",
                    "exampleTarget": "A decir verdad, no lo había pensado.",
                    "exampleFr": "À vrai dire, je n'y avais pas pensé.",
                }
            ],
        },
    },
    {
        "id": "nuance-no-es-tan",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Pas si... que",
                    "usage": "Relativise un adjectif ou une qualité.",
                    "exampleTarget": "Ce film n'est pas si long que ça.",
                    "exampleFr": "Ce film n'est pas si long que ça.",
                }
            ],
            "es": [
                {
                    "text": "No es tan... como",
                    "usage": "Construit une comparaison atténuée.",
                    "exampleTarget": "No es tan complicado como parece.",
                    "exampleFr": "Ce n'est pas si compliqué que ça en a l'air.",
                }
            ],
        },
    },
    {
        "id": "nuance-puede-que",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Il se peut que",
                    "usage": "Exprime une possibilité moyenne.",
                    "exampleTarget": "Il se peut que nous arrivions plus tard.",
                    "exampleFr": "Il se peut que nous arrivions plus tard.",
                }
            ],
            "es": [
                {
                    "text": "Puede que",
                    "usage": "Introduit une hypothèse ou un doute.",
                    "exampleTarget": "Puede que llueva esta tarde.",
                    "exampleFr": "Il se peut qu'il pleuve cet après-midi.",
                }
            ],
        },
    },
    {
        "id": "nuance-no-es-que",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Ce n'est pas que..., mais plutôt que...",
                    "usage": "Permet de corriger une perception erronée.",
                    "exampleTarget": "Ce n'est pas que je refuse, mais plutôt que j'hésite.",
                    "exampleFr": "Ce n'est pas que je refuse, mais plutôt que j'hésite.",
                }
            ],
            "es": [
                {
                    "text": "No es que..., sino que...",
                    "usage": "Structure contrastive pour expliquer une nuance.",
                    "exampleTarget": "No es que no quiera, sino que no puedo.",
                    "exampleFr": "Ce n'est pas que je ne veuille pas, mais que je ne peux pas.",
                }
            ],
        },
    },
    {
        "id": "nuance-no-necesariamente",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Pas forcément",
                    "usage": "Réduit la portée d'une affirmation.",
                    "exampleTarget": "Ce n'est pas forcément un problème.",
                    "exampleFr": "Ce n'est pas forcément un problème.",
                }
            ],
            "es": [
                {
                    "text": "No necesariamente",
                    "usage": "Modère une affirmation trop absolue.",
                    "exampleTarget": "No necesariamente es una mala señal.",
                    "exampleFr": "Ce n'est pas forcément un mauvais signe.",
                }
            ],
        },
    },
    {
        "id": "nuance-en-cierto-modo",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "D'une certaine manière",
                    "usage": "Permet de prendre de la distance vis-à-vis de ce qu'on dit.",
                    "exampleTarget": "D'une certaine manière, c'était prévu.",
                    "exampleFr": "D'une certaine manière, c'était prévu.",
                }
            ],
            "es": [
                {
                    "text": "En cierto modo",
                    "usage": "Exprime une approximation ou une réserve.",
                    "exampleTarget": "En cierto modo, ya lo sabíamos.",
                    "exampleFr": "D'une certaine manière, nous le savions déjà.",
                }
            ],
        },
    },
    {
        "id": "nuance-supongo-que",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Je suppose que",
                    "usage": "Montre une incertitude polie.",
                    "exampleTarget": "Je suppose que tout ira bien.",
                    "exampleFr": "Je suppose que tout ira bien.",
                }
            ],
            "es": [
                {
                    "text": "Supongo que",
                    "usage": "Exprime une supposition sans certitude.",
                    "exampleTarget": "Supongo que llegarán pronto.",
                    "exampleFr": "Je suppose qu'ils arriveront bientôt.",
                }
            ],
        },
    },
    {
        "id": "nuance-cabe-la-posibilidad",
        "meta": {
            "category": "Nuance et opinions",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Il est possible que",
                    "usage": "Exprime une possibilité ouverte.",
                    "exampleTarget": "Il est possible que le train soit en retard.",
                    "exampleFr": "Il est possible que le train soit en retard.",
                }
            ],
            "es": [
                {
                    "text": "Cabe la posibilidad de que",
                    "usage": "Construction formelle pour évoquer une possibilité.",
                    "exampleTarget": "Cabe la posibilidad de que cambie el horario.",
                    "exampleFr": "Il est possible que l'horaire change.",
                }
            ],
        },
    },
    {
        "id": "temps-mientras",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Pendant que",
                    "usage": "Décrit deux actions simultanées.",
                    "exampleTarget": "Je lis pendant que tu cuisines.",
                    "exampleFr": "Je lis pendant que tu cuisines.",
                }
            ],
            "es": [
                {
                    "text": "Mientras",
                    "usage": "Relie deux actions synchrones.",
                    "exampleTarget": "Yo trabajo mientras ellos descansan.",
                    "exampleFr": "Je travaille pendant qu'ils se reposent.",
                }
            ],
        },
    },
    {
        "id": "temps-luego",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Ensuite",
                    "usage": "Fait avancer le récit dans le temps.",
                    "exampleTarget": "Nous avons mangé, ensuite nous sommes sortis.",
                    "exampleFr": "Nous avons mangé, ensuite nous sommes sortis.",
                },
                {
                    "text": "Plus tard",
                    "usage": "Fait référence à un moment ultérieur.",
                    "exampleTarget": "On verra ça plus tard.",
                    "exampleFr": "On verra ça plus tard.",
                },
            ],
            "es": [
                {
                    "text": "Luego",
                    "usage": "Signifie « ensuite » ou « plus tard » selon le contexte.",
                    "exampleTarget": "Primero comemos y luego salimos.",
                    "exampleFr": "D'abord on mange et ensuite on sort.",
                }
            ],
        },
    },
    {
        "id": "temps-en-cuanto",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Dès que",
                    "usage": "Indique que quelque chose se produit immédiatement après.",
                    "exampleTarget": "Appelle-moi dès que tu arrives.",
                    "exampleFr": "Appelle-moi dès que tu arrives.",
                }
            ],
            "es": [
                {
                    "text": "En cuanto",
                    "usage": "Exprime une action qui suit immédiatement une autre.",
                    "exampleTarget": "En cuanto llegue, te aviso.",
                    "exampleFr": "Dès que j'arrive, je te préviens.",
                },
                {
                    "text": "Tan pronto como",
                    "usage": "Synonyme qui insiste sur la rapidité.",
                    "exampleTarget": "Tan pronto como termine, te llamo.",
                    "exampleFr": "Dès que je finis, je t'appelle.",
                },
            ],
        },
    },
    {
        "id": "temps-a-menudo",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Souvent",
                    "usage": "Signale un événement récurrent.",
                    "exampleTarget": "Je voyage souvent pour le travail.",
                    "exampleFr": "Je voyage souvent pour le travail.",
                }
            ],
            "es": [
                {
                    "text": "A menudo",
                    "usage": "Adverbe fréquentiel équivalent à « souvent ».",
                    "exampleTarget": "Voy a menudo al teatro.",
                    "exampleFr": "Je vais souvent au théâtre.",
                }
            ],
        },
    },
    {
        "id": "temps-al-rato",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "familier",
        },
        "terms": {
            "fr": [
                {
                    "text": "Un peu plus tard",
                    "usage": "Parle d'un délai court et imprécis.",
                    "exampleTarget": "On se voit un peu plus tard ?",
                    "exampleFr": "On se voit un peu plus tard ?",
                }
            ],
            "es": [
                {
                    "text": "Al rato",
                    "usage": "Expression familière pour indiquer un petit moment plus tard.",
                    "exampleTarget": "Te llamo al rato para confirmar.",
                    "exampleFr": "Je t'appelle un peu plus tard pour confirmer.",
                }
            ],
        },
    },
    {
        "id": "temps-a-veces",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Parfois",
                    "usage": "Suggère une occurrence irrégulière.",
                    "exampleTarget": "Parfois je travaille le dimanche.",
                    "exampleFr": "Parfois je travaille le dimanche.",
                }
            ],
            "es": [
                {
                    "text": "A veces",
                    "usage": "Adverbe pour exprimer une fréquence occasionnelle.",
                    "exampleTarget": "A veces salgo a correr de noche.",
                    "exampleFr": "Parfois je vais courir la nuit.",
                }
            ],
        },
    },
    {
        "id": "temps-de-vez-en-cuando",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "De temps en temps",
                    "usage": "Fréquence faible mais régulière.",
                    "exampleTarget": "De temps en temps, je change de trajet.",
                    "exampleFr": "De temps en temps, je change de trajet.",
                }
            ],
            "es": [
                {
                    "text": "De vez en cuando",
                    "usage": "Expression très courante pour parler d'occasionnel.",
                    "exampleTarget": "De vez en cuando cenamos fuera.",
                    "exampleFr": "De temps en temps, nous dînons dehors.",
                }
            ],
        },
    },
    {
        "id": "temps-casi-nunca",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Presque jamais",
                    "usage": "Indique une fréquence très faible.",
                    "exampleTarget": "Je mange presque jamais de dessert.",
                    "exampleFr": "Je mange presque jamais de dessert.",
                }
            ],
            "es": [
                {
                    "text": "Casi nunca",
                    "usage": "Renforce l'idée de rareté absolue.",
                    "exampleTarget": "Casi nunca veo televisión.",
                    "exampleFr": "Je ne regarde presque jamais la télévision.",
                }
            ],
        },
    },
    {
        "id": "temps-todavia",
        "meta": {
            "category": "Temps et fréquences",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Encore",
                    "usage": "Indique qu'une action continue dans le présent.",
                    "exampleTarget": "Je réfléchis encore à la réponse.",
                    "exampleFr": "Je réfléchis encore à la réponse.",
                }
            ],
            "es": [
                {
                    "text": "Todavía",
                    "usage": "Parle d'une action ou d'un état qui continue.",
                    "exampleTarget": "Todavía no sé qué hacer.",
                    "exampleFr": "Je ne sais toujours pas quoi faire.",
                },
                {
                    "text": "Aún",
                    "usage": "Variante plus littéraire avec le même sens.",
                    "exampleTarget": "Aún espero tu mensaje.",
                    "exampleFr": "J'attends encore ton message.",
                },
            ],
        },
    },
    {
        "id": "restriction-a-pesar-de",
        "meta": {
            "category": "Restriction et limitation",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Malgré",
                    "usage": "Introduit une concession forte.",
                    "exampleTarget": "Malgré la pluie, ils sont venus.",
                    "exampleFr": "Malgré la pluie, ils sont venus.",
                }
            ],
            "es": [
                {
                    "text": "A pesar de",
                    "usage": "Montre qu'un obstacle n'empêche pas l'action.",
                    "exampleTarget": "A pesar de la distancia, seguimos en contacto.",
                    "exampleFr": "Malgré la distance, nous restons en contact.",
                }
            ],
        },
    },
    {
        "id": "restriction-ni-siquiera",
        "meta": {
            "category": "Restriction et limitation",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Même pas",
                    "usage": "Souligne une absence totale.",
                    "exampleTarget": "Il n'a même pas appelé.",
                    "exampleFr": "Il n'a même pas appelé.",
                }
            ],
            "es": [
                {
                    "text": "Ni siquiera",
                    "usage": "Renforce la négation.",
                    "exampleTarget": "Ni siquiera contestó el mensaje.",
                    "exampleFr": "Il n'a même pas répondu au message.",
                }
            ],
        },
    },
    {
        "id": "restriction-tampoco",
        "meta": {
            "category": "Restriction et limitation",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Non plus",
                    "usage": "S'utilise pour prolonger une négation.",
                    "exampleTarget": "Je ne l'ai pas vu non plus.",
                    "exampleFr": "Je ne l'ai pas vu non plus.",
                }
            ],
            "es": [
                {
                    "text": "Tampoco",
                    "usage": "Permet d'ajouter une négation supplémentaire.",
                    "exampleTarget": "No fui, tampoco tenía ganas.",
                    "exampleFr": "Je n'y suis pas allé, je n'en avais pas envie non plus.",
                }
            ],
        },
    },
    {
        "id": "restriction-solo",
        "meta": {
            "category": "Restriction et limitation",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Seulement",
                    "usage": "Limite une quantité ou une action.",
                    "exampleTarget": "Nous avons seulement deux heures.",
                    "exampleFr": "Nous avons seulement deux heures.",
                }
            ],
            "es": [
                {
                    "text": "Solo",
                    "usage": "Indique une restriction quantitative.",
                    "exampleTarget": "Solo necesito diez minutos.",
                    "exampleFr": "J'ai seulement besoin de dix minutes.",
                },
                {
                    "text": "Solamente",
                    "usage": "Variante légèrement plus formelle.",
                    "exampleTarget": "Solamente aceptamos reservas en línea.",
                    "exampleFr": "Nous acceptons seulement les réservations en ligne.",
                },
            ],
        },
    },
    {
        "id": "restriction-excepto",
        "meta": {
            "category": "Restriction et limitation",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Sauf",
                    "usage": "Exclut un élément d'un ensemble.",
                    "exampleTarget": "Tout est prêt sauf les boissons.",
                    "exampleFr": "Tout est prêt sauf les boissons.",
                }
            ],
            "es": [
                {
                    "text": "Excepto",
                    "usage": "Exclut une partie d'un groupe.",
                    "exampleTarget": "Todos aprobaron excepto Luis.",
                    "exampleFr": "Tout le monde a réussi sauf Luis.",
                },
                {
                    "text": "Salvo",
                    "usage": "Synonyme au ton légèrement plus soutenu.",
                    "exampleTarget": "Salvo el primer punto, estoy de acuerdo.",
                    "exampleFr": "Sauf le premier point, je suis d'accord.",
                },
            ],
        },
    },
    {
        "id": "clarification-es-decir",
        "meta": {
            "category": "Clarification et explication",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "C'est-à-dire",
                    "usage": "Permet de reformuler une idée.",
                    "exampleTarget": "Nous devons avancer, c'est-à-dire finaliser le plan.",
                    "exampleFr": "Nous devons avancer, c'est-à-dire finaliser le plan.",
                },
                {
                    "text": "Autrement dit",
                    "usage": "Présente la même idée sous un autre angle.",
                    "exampleTarget": "Autrement dit, il faudra patienter.",
                    "exampleFr": "Autrement dit, il faudra patienter.",
                },
            ],
            "es": [
                {
                    "text": "Es decir",
                    "usage": "Connecteur fréquent pour expliquer ou reformuler.",
                    "exampleTarget": "Tenemos que salir antes, es decir, a las siete.",
                    "exampleFr": "Nous devons partir plus tôt, c'est-à-dire à sept heures.",
                },
            ],
        },
    },
    {
        "id": "clarification-en-otras-palabras",
        "meta": {
            "category": "Clarification et explication",
            "type": "expression",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Dit autrement",
                    "usage": "Introduit une reformulation simple.",
                    "exampleTarget": "Dit autrement, il faut être prêt.",
                    "exampleFr": "Dit autrement, il faut être prêt.",
                }
            ],
            "es": [
                {
                    "text": "En otras palabras",
                    "usage": "Permet de clarifier avec d'autres mots.",
                    "exampleTarget": "En otras palabras, no habrá cambios.",
                    "exampleFr": "Dit autrement, il n'y aura pas de changements.",
                },
                {
                    "text": "Dicho de otra manera",
                    "usage": "Alternative pour reformuler doucement.",
                    "exampleTarget": "Dicho de otra manera, debemos esperar.",
                    "exampleFr": "Dit autrement, nous devons attendre.",
                },
            ],
        },
    },
    {
        "id": "clarification-o-sea",
        "meta": {
            "category": "Clarification et explication",
            "type": "expression",
            "register": "familier",
        },
        "terms": {
            "fr": [
                {
                    "text": "Donc en gros",
                    "usage": "Résumé informel d'une situation.",
                    "exampleTarget": "Donc en gros, on reporte tout.",
                    "exampleFr": "Donc en gros, on reporte tout.",
                }
            ],
            "es": [
                {
                    "text": "O sea que",
                    "usage": "Version familière pour reformuler ou conclure.",
                    "exampleTarget": "O sea que no vienes mañana.",
                    "exampleFr": "Donc en gros tu ne viens pas demain.",
                }
            ],
        },
    },
    {
        "id": "vocab-maleta",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Valise",
                    "usage": "Bagage rigide ou souple pour voyager.",
                    "exampleTarget": "Ma valise est prête.",
                    "exampleFr": "Ma valise est prête.",
                }
            ],
            "es": [
                {
                    "text": "Maleta",
                    "usage": "Bagage utilisé pour transporter ses affaires.",
                    "exampleTarget": "La maleta está lista para el viaje.",
                    "exampleFr": "La valise est prête pour le voyage.",
                }
            ],
        },
    },
    {
        "id": "vocab-pies",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Pieds",
                    "usage": "Partie du corps qui touche le sol.",
                    "exampleTarget": "J'ai froid aux pieds.",
                    "exampleFr": "J'ai froid aux pieds.",
                }
            ],
            "es": [
                {
                    "text": "Pies",
                    "usage": "Partie du corps située à l'extrémité des jambes.",
                    "exampleTarget": "Me duelen los pies después de correr.",
                    "exampleFr": "J'ai mal aux pieds après avoir couru.",
                }
            ],
        },
    },
    {
        "id": "vocab-despacio",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Lentement",
                    "usage": "Adverbe qui décrit un rythme calme.",
                    "exampleTarget": "Marche lentement pour profiter du paysage.",
                    "exampleFr": "Marche lentement pour profiter du paysage.",
                }
            ],
            "es": [
                {
                    "text": "Despacio",
                    "usage": "Indique qu'il faut ralentir.",
                    "exampleTarget": "Habla despacio, por favor.",
                    "exampleFr": "Parle lentement, s'il te plaît.",
                }
            ],
        },
    },
    {
        "id": "vocab-algo",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Quelque chose",
                    "usage": "Renvoie à un objet ou une idée non précisés.",
                    "exampleTarget": "Tu veux quelque chose à boire ?",
                    "exampleFr": "Tu veux quelque chose à boire ?",
                }
            ],
            "es": [
                {
                    "text": "Algo",
                    "usage": "Mot très courant pour désigner une chose indéfinie.",
                    "exampleTarget": "Tengo algo que contarte.",
                    "exampleFr": "J'ai quelque chose à te raconter.",
                }
            ],
        },
    },
    {
        "id": "vocab-siguiente",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Suivant",
                    "usage": "Indique l'élément qui vient après.",
                    "exampleTarget": "Quel est le client suivant ?",
                    "exampleFr": "Quel est le client suivant ?",
                }
            ],
            "es": [
                {
                    "text": "Siguiente",
                    "usage": "Désigne ce qui arrive après dans un ordre.",
                    "exampleTarget": "El siguiente turno es tuyo.",
                    "exampleFr": "Le tour suivant est le tien.",
                }
            ],
        },
    },
    {
        "id": "vocab-verano",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Été",
                    "usage": "Saison chaude de l'année.",
                    "exampleTarget": "L'été, on va à la mer.",
                    "exampleFr": "L'été, on va à la mer.",
                }
            ],
            "es": [
                {
                    "text": "Verano",
                    "usage": "Saison la plus chaude.",
                    "exampleTarget": "En verano viajamos a la costa.",
                    "exampleFr": "En été nous voyageons sur la côte.",
                }
            ],
        },
    },
    {
        "id": "vocab-almuerzo",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Déjeuner",
                    "usage": "Repas de la mi-journée.",
                    "exampleTarget": "Le déjeuner est prêt.",
                    "exampleFr": "Le déjeuner est prêt.",
                }
            ],
            "es": [
                {
                    "text": "Almuerzo",
                    "usage": "Nom du repas pris en milieu de journée.",
                    "exampleTarget": "El almuerzo se sirve a las dos.",
                    "exampleFr": "Le déjeuner est servi à deux heures.",
                },
                {
                    "text": "Almorzar",
                    "usage": "Verbe correspondant à l'action de déjeuner.",
                    "exampleTarget": "Vamos a almorzar con Marta.",
                    "exampleFr": "Nous allons déjeuner avec Marta.",
                },
            ],
        },
    },
    {
        "id": "vocab-silla",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Chaise",
                    "usage": "Meuble sur lequel on s'assoit.",
                    "exampleTarget": "Cette chaise est confortable.",
                    "exampleFr": "Cette chaise est confortable.",
                }
            ],
            "es": [
                {
                    "text": "Silla",
                    "usage": "Meuble utilisé pour s'asseoir.",
                    "exampleTarget": "Pon la silla junto a la mesa.",
                    "exampleFr": "Place la chaise près de la table.",
                }
            ],
        },
    },
    {
        "id": "vocab-bano",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Toilettes",
                    "usage": "Pièce dédiée à l'hygiène.",
                    "exampleTarget": "Les toilettes sont au fond du couloir.",
                    "exampleFr": "Les toilettes sont au fond du couloir.",
                }
            ],
            "es": [
                {
                    "text": "Baño",
                    "usage": "Terme générique pour les toilettes ou la salle de bain.",
                    "exampleTarget": "El baño está ocupado.",
                    "exampleFr": "La salle de bain est occupée.",
                },
                {
                    "text": "Aseo",
                    "usage": "Mot plus courant en Espagne pour désigner les toilettes.",
                    "exampleTarget": "¿Dónde está el aseo?",
                    "exampleFr": "Où sont les toilettes ?",
                },
            ],
        },
    },
    {
        "id": "vocab-firma",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Signature",
                    "usage": "Trace écrite validant un document.",
                    "exampleTarget": "Votre signature est requise ici.",
                    "exampleFr": "Votre signature est requise ici.",
                }
            ],
            "es": [
                {
                    "text": "Firma",
                    "usage": "Équivalent de la signature officielle.",
                    "exampleTarget": "Necesito tu firma en este contrato.",
                    "exampleFr": "J'ai besoin de ta signature sur ce contrat.",
                }
            ],
        },
    },
    {
        "id": "vocab-almacen",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Entrepôt",
                    "usage": "Lieu où l'on stocke des marchandises.",
                    "exampleTarget": "L'entrepôt ouvre à huit heures.",
                    "exampleFr": "L'entrepôt ouvre à huit heures.",
                }
            ],
            "es": [
                {
                    "text": "Almacén",
                    "usage": "Lieu de stockage ou grand magasin selon le contexte.",
                    "exampleTarget": "El almacén guarda toda la mercancía.",
                    "exampleFr": "L'entrepôt conserve toute la marchandise.",
                }
            ],
        },
    },
    {
        "id": "vocab-madrugada",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Aube",
                    "usage": "Moment très tôt le matin.",
                    "exampleTarget": "Je me lève à l'aube pour courir.",
                    "exampleFr": "Je me lève à l'aube pour courir.",
                }
            ],
            "es": [
                {
                    "text": "Madrugada",
                    "usage": "Heures qui précèdent le lever du soleil.",
                    "exampleTarget": "Llegamos de viaje de madrugada.",
                    "exampleFr": "Nous sommes arrivés de voyage à l'aube.",
                }
            ],
        },
    },
    {
        "id": "vocab-nublado",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Nuageux",
                    "usage": "Adjectif décrivant un ciel couvert.",
                    "exampleTarget": "Le ciel reste nuageux.",
                    "exampleFr": "Le ciel reste nuageux.",
                }
            ],
            "es": [
                {
                    "text": "Nublado",
                    "usage": "Qualifie un ciel chargé de nuages.",
                    "exampleTarget": "Hoy está nublado todo el día.",
                    "exampleFr": "Aujourd'hui le ciel est nuageux toute la journée.",
                }
            ],
        },
    },
    {
        "id": "vocab-meta",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Objectif",
                    "usage": "But à atteindre.",
                    "exampleTarget": "Notre objectif est clair.",
                    "exampleFr": "Notre objectif est clair.",
                }
            ],
            "es": [
                {
                    "text": "Meta",
                    "usage": "But professionnel ou personnel.",
                    "exampleTarget": "Mi meta es aprender italiano.",
                    "exampleFr": "Mon objectif est d'apprendre l'italien.",
                }
            ],
        },
    },
    {
        "id": "vocab-salida",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Sortie",
                    "usage": "Point par lequel on quitte un lieu.",
                    "exampleTarget": "La sortie est signalée en vert.",
                    "exampleFr": "La sortie est signalée en vert.",
                },
                {
                    "text": "Départ",
                    "usage": "Instant où commence un trajet.",
                    "exampleTarget": "Le départ est prévu à midi.",
                    "exampleFr": "Le départ est prévu à midi.",
                },
            ],
            "es": [
                {
                    "text": "Salida",
                    "usage": "Peut signifier sortie ou départ selon le contexte.",
                    "exampleTarget": "La salida del vuelo es a las 14h.",
                    "exampleFr": "Le départ du vol est à 14 h.",
                }
            ],
        },
    },
    {
        "id": "vocab-ola",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Vague",
                    "usage": "Mouvement de l'eau dans la mer.",
                    "exampleTarget": "La vague était énorme.",
                    "exampleFr": "La vague était énorme.",
                }
            ],
            "es": [
                {
                    "text": "Ola",
                    "usage": "Onde produite par le vent sur la mer.",
                    "exampleTarget": "La ola rompió cerca de la orilla.",
                    "exampleFr": "La vague a déferlé près du rivage.",
                }
            ],
        },
    },
    {
        "id": "vocab-arriba",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "En haut",
                    "usage": "Indique une position supérieure.",
                    "exampleTarget": "Les cartons sont en haut.",
                    "exampleFr": "Les cartons sont en haut.",
                }
            ],
            "es": [
                {
                    "text": "Arriba",
                    "usage": "Adverbe indiquant le haut.",
                    "exampleTarget": "La ventana está arriba.",
                    "exampleFr": "La fenêtre est en haut.",
                }
            ],
        },
    },
    {
        "id": "vocab-abajo",
        "meta": {
            "category": "Vocabulaire",
            "type": "mot",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "En bas",
                    "usage": "Indique une position inférieure.",
                    "exampleTarget": "On t'attend en bas.",
                    "exampleFr": "On t'attend en bas.",
                }
            ],
            "es": [
                {
                    "text": "Abajo",
                    "usage": "Adverbe indiquant le bas.",
                    "exampleTarget": "El coche está abajo.",
                    "exampleFr": "La voiture est en bas.",
                }
            ],
        },
    },
    {
        "id": "phrases-donde-esta-el-bano",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Où sont les toilettes ?",
                    "usage": "Question pratique quand on arrive dans un lieu.",
                    "exampleTarget": "Bonjour, où sont les toilettes ?",
                    "exampleFr": "Bonjour, où sont les toilettes ?",
                }
            ],
            "es": [
                {
                    "text": "¿Dónde está el baño?",
                    "usage": "Question essentielle dans un endroit public.",
                    "exampleTarget": "Disculpa, ¿dónde está el baño?",
                    "exampleFr": "Excusez-moi, où sont les toilettes ?",
                }
            ],
        },
    },
    {
        "id": "phrases-que-tiempo-hace",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Quel temps fait-il ?",
                    "usage": "Question fréquente pour préparer la journée.",
                    "exampleTarget": "Salut, quel temps fait-il chez toi ?",
                    "exampleFr": "Salut, quel temps fait-il chez toi ?",
                }
            ],
            "es": [
                {
                    "text": "¿Qué tiempo hace?",
                    "usage": "Permet de demander la météo actuelle.",
                    "exampleTarget": "Buenos días, ¿qué tiempo hace hoy?",
                    "exampleFr": "Bonjour, quel temps fait-il aujourd'hui ?",
                }
            ],
        },
    },
    {
        "id": "phrases-me-duele",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "J'ai mal...",
                    "usage": "Permet de signaler une douleur.",
                    "exampleTarget": "J'ai mal à la tête depuis ce matin.",
                    "exampleFr": "J'ai mal à la tête depuis ce matin.",
                }
            ],
            "es": [
                {
                    "text": "Me duele...",
                    "usage": "Expression clé pour parler d'une douleur.",
                    "exampleTarget": "Me duele la espalda cuando me siento.",
                    "exampleFr": "J'ai mal au dos quand je m'assois.",
                }
            ],
        },
    },
    {
        "id": "phrases-estoy-enfermo",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Je suis malade",
                    "usage": "Indique que l'on ne peut pas participer.",
                    "exampleTarget": "Je suis malade, je reste à la maison.",
                    "exampleFr": "Je suis malade, je reste à la maison.",
                }
            ],
            "es": [
                {
                    "text": "Estoy enfermo",
                    "usage": "Phrase utile pour avertir quelqu'un.",
                    "exampleTarget": "Estoy enfermo, no puedo salir.",
                    "exampleFr": "Je suis malade, je ne peux pas sortir.",
                }
            ],
        },
    },
    {
        "id": "phrases-tengo-que",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Je dois...",
                    "usage": "Annonce une obligation personnelle.",
                    "exampleTarget": "Je dois terminer ce dossier aujourd'hui.",
                    "exampleFr": "Je dois terminer ce dossier aujourd'hui.",
                }
            ],
            "es": [
                {
                    "text": "Tengo que...",
                    "usage": "Formule pour indiquer une obligation.",
                    "exampleTarget": "Tengo que estudiar esta noche.",
                    "exampleFr": "Je dois étudier ce soir.",
                }
            ],
        },
    },
    {
        "id": "phrases-tengo-prisa",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Je suis pressé",
                    "usage": "Explique qu'on manque de temps.",
                    "exampleTarget": "Je suis pressé, on se parle plus tard.",
                    "exampleFr": "Je suis pressé, on se parle plus tard.",
                }
            ],
            "es": [
                {
                    "text": "Tengo prisa",
                    "usage": "Indique l'urgence d'une situation.",
                    "exampleTarget": "Tengo prisa, llámame luego.",
                    "exampleFr": "Je suis pressé, appelle-moi plus tard.",
                }
            ],
        },
    },
    {
        "id": "phrases-no-estoy-de-acuerdo",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "Je ne suis pas d'accord",
                    "usage": "Exprime un désaccord respectueux.",
                    "exampleTarget": "Je ne suis pas d'accord avec cette décision.",
                    "exampleFr": "Je ne suis pas d'accord avec cette décision.",
                }
            ],
            "es": [
                {
                    "text": "No estoy de acuerdo",
                    "usage": "Pour marquer poliment une opinion différente.",
                    "exampleTarget": "No estoy de acuerdo con esa propuesta.",
                    "exampleFr": "Je ne suis pas d'accord avec cette proposition.",
                }
            ],
        },
    },
    {
        "id": "phrases-tengo-ganas",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "J'ai envie de...",
                    "usage": "Exprime une envie ou un désir.",
                    "exampleTarget": "J'ai envie de voyager bientôt.",
                    "exampleFr": "J'ai envie de voyager bientôt.",
                }
            ],
            "es": [
                {
                    "text": "Tengo ganas de...",
                    "usage": "Permet de partager ce dont on a envie.",
                    "exampleTarget": "Tengo ganas de salir a caminar.",
                    "exampleFr": "J'ai envie de sortir marcher.",
                }
            ],
        },
    },
    {
        "id": "phrases-tengo-sueno",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "J'ai sommeil",
                    "usage": "On l'emploie pour dire qu'on veut dormir.",
                    "exampleTarget": "J'ai sommeil, je vais me coucher.",
                    "exampleFr": "J'ai sommeil, je vais me coucher.",
                }
            ],
            "es": [
                {
                    "text": "Tengo sueño",
                    "usage": "Exprime la fatigue et l'envie de dormir.",
                    "exampleTarget": "Tengo sueño, me voy a la cama.",
                    "exampleFr": "J'ai sommeil, je vais au lit.",
                }
            ],
        },
    },
    {
        "id": "phrases-tengo-miedo",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "J'ai peur",
                    "usage": "Permet d'admettre sa crainte.",
                    "exampleTarget": "J'ai peur de prendre l'avion.",
                    "exampleFr": "J'ai peur de prendre l'avion.",
                }
            ],
            "es": [
                {
                    "text": "Tengo miedo",
                    "usage": "Annonce une crainte ou une inquiétude.",
                    "exampleTarget": "Tengo miedo de las alturas.",
                    "exampleFr": "J'ai peur du vide.",
                }
            ],
        },
    },
    {
        "id": "phrases-tengo-razon",
        "meta": {
            "category": "Phrases utiles",
            "type": "phrase",
            "register": "neutre",
        },
        "terms": {
            "fr": [
                {
                    "text": "J'ai raison",
                    "usage": "Permet de défendre son point de vue.",
                    "exampleTarget": "Tu vois, j'ai raison depuis le début.",
                    "exampleFr": "Tu vois, j'ai raison depuis le début.",
                }
            ],
            "es": [
                {
                    "text": "Tengo razón",
                    "usage": "Affirme avec assurance qu'on dit vrai.",
                    "exampleTarget": "Sé que tengo razón en este tema.",
                    "exampleFr": "Je sais que j'ai raison sur ce sujet.",
                }
            ],
        },
    },
]

ENTRY_BY_FR_KEY: dict[str, dict] = {}

def canonical_fr_key(text: str) -> str:
    return re.sub(r'\s+', ' ', text.strip().lower())


def register_entry(entry: dict) -> None:
    fr_terms = entry.get('terms', {}).get('fr') or []
    if not fr_terms:
        return
    fr_text = fr_terms[0].get('text', '')
    if not fr_text:
        return
    ENTRY_BY_FR_KEY[canonical_fr_key(fr_text)] = entry


for existing_entry in dataset:
    register_entry(existing_entry)


def slugify(prefix: str, text: str) -> str:
    normalized = (
        unicodedata.normalize("NFD", text)
        .encode("ascii", "ignore")
        .decode("ascii")
    )
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
    return f"{prefix}-{normalized or 'entree'}"


def build_entry(
    prefix: str,
    category: str,
    entry_type: str,
    register: str,
    entry_data: dict,
    language_code: str,
    default_usage: str,
) -> dict:
    text = entry_data["text"]
    fr_text = entry_data["fr"]
    usage = entry_data.get("usage") or default_usage
    notes = entry_data.get("notes")
    fr_example = entry_data.get("fr_example") or generate_example_sentence(fr_text, "fr")
    target_example = entry_data.get("example_target") or generate_example_sentence(text, language_code)
    target_example_fr = entry_data.get("example_fr") or generate_example_sentence(fr_text, "fr")

    entry_id = entry_data.get("id") or slugify(prefix, text)

    fr_variant = {
        "text": fr_text,
        "usage": usage,
        "exampleTarget": fr_example,
        "exampleFr": fr_example,
    }

    target_variant = {
        "text": text,
        "usage": usage,
        "exampleTarget": target_example,
        "exampleFr": target_example_fr,
    }
    if notes:
        target_variant["notes"] = notes

    terms = {
        "fr": [fr_variant],
        language_code: [target_variant],
    }

    return {
        "id": entry_id,
        "meta": {
            "category": category,
            "type": entry_type,
            "register": register,
        },
        "terms": terms,
    }


def extend_with_sections(sections: list[dict], language_code: str) -> None:
    for section in sections:
        for entry in section["entries"]:
            entry_data = build_entry(
                prefix=section["prefix"],
                category=section["category"],
                entry_type=section["type"],
                register=section["register"],
                entry_data=entry,
                language_code=language_code,
                default_usage=section["usage"],
            )
            merge_or_append_entry(entry_data, language_code)


def clean_text(value: str) -> str:
    replacements = {"…": "...", "’": "'", "“": '"', "”": '"'}
    for old, new in replacements.items():
        value = value.replace(old, new)
    return " ".join(value.strip().split())


def expand_variants(source: str, target: str) -> list[dict]:
    source_variants = [clean_text(part) for part in source.split("/") if clean_text(part)]
    if not source_variants:
        return []
    if len(source_variants) == 1:
        target_variants = [clean_text(target)]
    else:
        target_variants = [clean_text(part) for part in target.split("/") if clean_text(part)]
        if not target_variants:
            target_variants = ["Traduction manquante"]
        if len(target_variants) == 1:
            target_variants = target_variants * len(source_variants)
    results = []
    for idx, text in enumerate(source_variants):
        fr_text = target_variants[idx] if idx < len(target_variants) else target_variants[-1]
        results.append({"text": text, "fr": fr_text})
    return results


def parse_entries(block: str) -> list[dict]:
    entries: list[dict] = []
    for raw_line in block.strip().splitlines():
        line = raw_line.strip()
        if not line or not line.startswith(("-", "*")):
            continue
        cleaned = line.lstrip("-* ").strip()
        lowered = cleaned.lower()
        if lowered.startswith("exemple") or lowered.startswith("example"):
            continue
        separator = "→" if "→" in cleaned else ":"
        if separator not in cleaned:
            continue
        source, target = cleaned.split(separator, 1)
        entries.extend(expand_variants(source.strip(), target.strip()))
    return entries


EXAMPLE_TEMPLATES = {
    "fr": [
        'Je lui ai demandé : « {text} ».',
        'En souriant, elle a répondu : « {text} ».',
        'Avant de partir, ils ont répété : « {text} ».',
        'Au téléphone, j\'ai entendu : « {text} ».',
        'Dans l\'ascenseur, quelqu\'un a lancé : « {text} ».',
        'Pendant la réunion, on a noté : « {text} ».',
    ],
    "es": [
        'Le pregunté: «{text}».',
        'Con calma, él respondió: «{text}».',
        'Al despedirnos, todos dijeron: «{text}».',
        'Por teléfono escuché: «{text}».',
        'En la mesa alguien comentó: «{text}».',
        'Antes de salir repitieron: «{text}».',
    ],
    "en": [
        'I asked her, "{text}".',
        'He answered softly, "{text}".',
        'Before we left, everyone said "{text}".',
        'On the call I heard someone say "{text}".',
        'At the table, they repeated "{text}".',
        'While closing the door, she whispered "{text}".',
    ],
    "it": [
        'Gli ho chiesto: «{text}».',
        'Con calma mi ha risposto: «{text}».',
        'Prima di uscire tutti hanno detto: «{text}».',
        'Al telefono ho sentito: «{text}».',
        'A tavola qualcuno ha ripetuto: «{text}».',
        'In corridoio ha sussurrato: «{text}».',
    ],
    "pt": [
        'Perguntei: «{text}».',
        'Ele respondeu tranquilo: «{text}».',
        'Antes de irmos, todos disseram: «{text}».',
        'No telefone ouvi: «{text}».',
        'Na mesa alguém comentou: «{text}».',
        'Ao sair, repeti: «{text}».',
    ],
    "ru": [
        'Я спросил: «{text}».',
        'Он спокойно ответил: «{text}».',
        'Перед уходом все сказали: «{text}».',
        'По телефону я услышал: «{text}».',
        'За столом кто-то повторил: «{text}».',
        'У двери она прошептала: «{text}».',
    ],
    "de": [
        'Ich fragte: „{text}“.',
        'Er antwortete ruhig: „{text}“.',
        'Vor dem Aufbruch sagten alle: „{text}“.',
        'Am Telefon hörte ich: „{text}“.',
        'Am Tisch wiederholte jemand: „{text}“.',
        'Im Flur flüsterte sie: „{text}“.',
    ],
}


def pick_template(language_code: str, text: str) -> str:
    options = EXAMPLE_TEMPLATES.get(language_code, EXAMPLE_TEMPLATES["en"])
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    index = int(digest, 16) % len(options)
    return options[index]


def generate_example_sentence(text: str, language_code: str) -> str:
    base = text.strip()
    template = pick_template(language_code, base or language_code)
    return template.format(text=base or "…")


def merge_or_append_entry(entry: dict, language_code: str) -> None:
    fr_terms = entry.get("terms", {}).get("fr") or []
    fr_text = fr_terms[0].get("text", "") if fr_terms else ""
    key = canonical_fr_key(fr_text) if fr_text else ""
    if not key:
        dataset.append(entry)
        return

    existing = ENTRY_BY_FR_KEY.get(key)
    if not existing:
        dataset.append(entry)
        ENTRY_BY_FR_KEY[key] = entry
        return

    if language_code == "fr":
        return

    new_variants = entry.get("terms", {}).get(language_code) or []
    if not new_variants:
        return

    existing_terms = existing.setdefault("terms", {})
    target_list = existing_terms.setdefault(language_code, [])
    existing_texts = {variant.get("text") for variant in target_list}

    for variant in new_variants:
        if variant.get("text") not in existing_texts:
            target_list.append(variant)


EN_COMMON = parse_entries(
    """
- Never mind → Peu importe
- Perhaps → Peut-être
- Overall → Dans l'ensemble
- Afterwards → Plus tard
- Every once in a while → De temps en temps
- All of a sudden → Tout à coup
- To deal with → Faire face à
- It was all worth it → Ça valait le coup
- Very tough → Très difficile
"""
)

EN_IDIOMS = parse_entries(
    """
- It's raining cats and dogs → Il pleut de fou
"""
)

EN_STUDIES = parse_entries(
    """
- Degree → Diplôme
- Deadlines → Délais
- To follow up → Relancer
- Relevant → Pertinent
- Seeking → Rechercher
- Dedicated → Dévoué
- To be willing to → Être disposé à
"""
)

EN_SENTIMENTS = parse_entries(
    """
- Eager → Désireux
- Willpower → Volonté
- Willingness → Volonté / disposition
- Behavior → Comportement
"""
)

EN_TRAVEL = parse_entries(
    """
- Abroad → À l'étranger
- Stay based : Séjourner à l'étranger
- Overseas → Outre-mer
- A long way → Une longue distance
- On the way → Sur le chemin
"""
)

EN_OBJECTS = parse_entries(
    """
- Jacket → Veste
- Carpet → Tapis
- Handkerchief → Mouchoir
- Gear → Matériel / équipement
- Belongings → Affaires
- Junk → Bazar
"""
)

EN_VERBS = parse_entries(
    """
- To get a hold of → Joindre
- To gather → Rassembler
- To mingle → Se mêler
- To tidy up → Ranger
- To scrub → Nettoyer
- To rub → Frotter
- To forgive → Pardonner
- To feed → Nourrir
- To foresee → Prévoir
- To pour → Verser
- To move along → Avancer / circuler
- To greet → Saluer
- To creep up → S'approcher furtivement
- To blend → Mélanger
"""
)

EN_CONCEPTS = parse_entries(
    """
- Fate → Destin
- Remains → Ce qui reste
- Noteworthy → Remarquable
- Exhibited → Exposé
- Upcoming → À venir
- Provided → Fourni / offert
- Honed → Perfectionné
"""
)

EN_TIME = parse_entries(
    """
- So long as → Tant que
- Prior → Antérieur
- To intend to → Avoir l'intention de
- Roughly → À peu près
- Slight → Léger
"""
)

EN_POSITION = parse_entries(
    """
- Aside : À part
- Inner : Intérieur
- Stretch : Étendue
- Bend it over : Plier en deux
- To roll up → S'enrouler / retrousser
"""
)

EN_EXPRESSIONS = parse_entries(
    """
* Without further ado : Sans plus attendre
* Settle for less : Se contenter de moins
* Among : Parmi
* Offenders : Délinquants
* Chaperone : Accompagnateur
* Allegedly : Prétendument
* Bust someone : Arrêter quelqu'un
* Got me trippin’ : M'a fait trébucher
* Underrated : Sous-estimé
* Thumb : Pouce
* Hip : Hanche
* Prolly : Progressivement
* Freedom of Speech : Liberté d'expression
"""
)

for entry in EN_EXPRESSIONS:
    if entry["text"].lower() == "prolly":
        entry["fr"] = "Probablement (familier)"
        entry["notes"] = "Abréviation informelle de « probably »."

EN_SLANG = parse_entries(
    """
- To bust someone → Arrêter quelqu'un
- Got me trippin’ → M'a perturbé
- Prolly → Probablement (familier)
"""
)

EN_ADVANCED = parse_entries(
    """
- Meticulous → Minutieux
- Tedious → Fastidieux
- Astounding → Étonnant
- Bewildered → Déconcerté
- Ephemeral → Éphémère
- Subtle → Subtil
- Perplexed → Perplexe
- Conspicuous → Très visible / voyant
"""
)

EN_USEFUL_EXP = parse_entries(
    """
- To go the extra mile → Faire un effort supplémentaire
- Under the weather → Ne pas se sentir bien
- Out of the blue → À l'improviste
- In the loop → Au courant
"""
)

EN_IDIOMATIC_PHRASES = parse_entries(
    """
- To hit the nail on the head → Mettre le doigt sur le problème
- To spill the beans → Vendre la mèche
- A blessing in disguise → Un mal pour un bien
- To bite off more than you can chew → Voir trop grand
- To burn the midnight oil → Travailler tard la nuit
"""
)

EN_CHALLENGING_VERBS = parse_entries(
    """
- To elude → Échapper à
- To mitigate → Atténuer
- To exacerbate → Aggraver
- To ponder → Réfléchir profondément
- To flourish → Prospérer
"""
)

EN_DESCRIPTIVE_ADJECTIVES = [
    {"text": "Unkempt", "fr": "Mal soigné", "notes": "Not tidy, messy."},
    {"text": "Ambivalent", "fr": "Ambivalent", "notes": "Having mixed feelings."},
    {
        "text": "Cumbersome",
        "fr": "Encombrant",
        "notes": "Large or heavy and difficult to handle.",
    },
    {"text": "Ostentatious", "fr": "Ostentatoire", "notes": "Designed to impress."},
    {"text": "Pristine", "fr": "Impeccable", "notes": "In perfect condition."},
]

ENGLISH_SECTIONS = [
    {
        "prefix": "en-common",
        "category": "Mots & phrases courantes (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression ou tournure fréquente en anglais courant.",
        "entries": EN_COMMON,
    },
    {
        "prefix": "en-idioms",
        "category": "Idiomes (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression idiomatique anglaise pour décrire une situation.",
        "entries": EN_IDIOMS,
    },
    {
        "prefix": "en-studies",
        "category": "Études & travail (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Vocabulaire professionnel ou académique courant.",
        "entries": EN_STUDIES,
    },
    {
        "prefix": "en-sentiments",
        "category": "Sentiments & état d'esprit (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot décrivant une émotion ou un comportement.",
        "entries": EN_SENTIMENTS,
    },
    {
        "prefix": "en-travel",
        "category": "Déplacements & voyages (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression pour parler de voyage ou de mobilité.",
        "entries": EN_TRAVEL,
    },
    {
        "prefix": "en-objects",
        "category": "Objets du quotidien (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nom courant pour un objet ou un effet personnel.",
        "entries": EN_OBJECTS,
    },
    {
        "prefix": "en-verbs",
        "category": "Verbes utiles (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Verbe anglais très utilisé dans la vie quotidienne.",
        "entries": EN_VERBS,
    },
    {
        "prefix": "en-concepts",
        "category": "Concepts & idées (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nom ou adjectif pour exprimer une notion abstraite.",
        "entries": EN_CONCEPTS,
    },
    {
        "prefix": "en-time",
        "category": "Temps & conditions (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression pour situer une condition ou une temporalité.",
        "entries": EN_TIME,
    },
    {
        "prefix": "en-position",
        "category": "Position & mouvement (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Mot ou expression décrivant une position ou un mouvement.",
        "entries": EN_POSITION,
    },
    {
        "prefix": "en-expressions",
        "category": "Expressions & mots utiles (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression pratique pour élargir son vocabulaire.",
        "entries": EN_EXPRESSIONS,
    },
    {
        "prefix": "en-slang",
        "category": "Slang (EN)",
        "type": "expression",
        "register": "argot",
        "usage": "Expression familière fréquemment entendue.",
        "entries": EN_SLANG,
    },
    {
        "prefix": "en-advanced",
        "category": "Advanced words (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot de vocabulaire soutenu.",
        "entries": EN_ADVANCED,
    },
    {
        "prefix": "en-useful-exp",
        "category": "Useful expressions (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression idiomatique courante.",
        "entries": EN_USEFUL_EXP,
    },
    {
        "prefix": "en-idiomatic-phrases",
        "category": "Idiomatic phrases (EN)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression idiomatique imagée.",
        "entries": EN_IDIOMATIC_PHRASES,
    },
    {
        "prefix": "en-challenging-verbs",
        "category": "Challenging verbs (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Verbe avancé souvent rencontré en lecture.",
        "entries": EN_CHALLENGING_VERBS,
    },
    {
        "prefix": "en-descriptive-adj",
        "category": "Descriptive adjectives (EN)",
        "type": "mot",
        "register": "neutre",
        "usage": "Adjectif précis pour décrire une situation.",
        "entries": EN_DESCRIPTIVE_ADJECTIVES,
    },
]


RU_SALUTATIONS = parse_entries(
    """
- добро утро (dobro utro) : Bonjour
- Привет : Salut
- Здравствуйте (zdravstvuyte) : Bonjour (formel)
- Добрый день (dobryy den') : Bonne journée
- Добрый вечер (dobryy vecher) : Bonsoir
- Спокойной ночи (spokoynoy nochi) : Bonne nuit
- До свидания (do svidaniya) : Au revoir
- Пока (poka) : Salut / Au revoir
"""
)

RU_COURTESY = parse_entries(
    """
- Спасибо (spasibo) : Merci
- Пожалуйста : S'il te plaît / De rien
- Извините : Excuse-moi / Pardon
"""
)

RU_STATE = parse_entries(
    """
- Как дела? : Comment ça va ?
- Нормально (normal'no) : Ça va
- Всё в порядке (vsyo v poryadke) : Tout va bien
- Хорошо : Super / Bien
- Ничего (nichego) : Rien / Pas de problème
"""
)

RU_IDENTIFICATION = parse_entries(
    """
- Меня зовут : Je m'appelle
- Как тебя зовут? (kak tebya zovut?) : Comment tu t'appelles ?
- Я не понимаю (ya ne ponimayu) : Je ne comprends pas
- Понял (ponyal) : J'ai compris
"""
)

RU_NEEDS = parse_entries(
    """
- Мне нужно... : J'ai besoin de...
- Где это? : Où est-ce ?
"""
)

RU_QUESTIONS = parse_entries(
    """
- Кто? : Qui ?
- Когда? : Quand ?
- Куда? : Où ?
- Какие? : Quel(s) / Quelle(s) ?
- Почему? (pochemu?) : Pourquoi ?
- Что? (chto?) : Qu'est-ce que ?
- Правда? : Est-ce que c'est vrai ?
- В чём дело? (v chyom delo?) : C'est quoi le problème ?
- Какие языки ты знаешь? (kakie yazyki ty znayesh?) : Tu parles quelles langues ?
"""
)

RU_CONJUNCTIONS = parse_entries(
    """
- Но (no) : Mais
- Хотя (khotya) : Même si
- Потому что : Parce que
- И : Et
- Или (ili) : Ou
- Если (yesli) : Si
- Тогда (togda) : Alors
- Однако (odnako) : Cependant
- Поэтому (poetomu) : C'est pourquoi / Donc
"""
)

RU_TIME_EXPRESSIONS = parse_entries(
    """
- Уже : Déjà
- Всегда (vsegda) : Toujours
- Никогда (nikogda) : Jamais
- Иногда (inogda) : Parfois
- Сначала (snachala) : D'abord
- Потом (potom) : Ensuite
- Сейчас (seychas) : Maintenant
"""
)

RU_ADVERBS = parse_entries(
    """
- Очень (ochen') : Vraiment / Très
- Может быть : Peut-être
- Наверное (navernoye) : Probablement
"""
)

RU_PARTICLES = parse_entries(
    """
- Его (yego) : Ça
- Есть (yest') : Avoir / Il y a
- Здесь (zdes') : Ici
- Тоже : Aussi
- Вместе (vmeste) : Ensemble
- Тут (tut) : Là / Ici
"""
)

RU_VERBS = parse_entries(
    """
- Знать (знаю / знаешь) : Savoir
- Хотеть (хочу / хочет) : Vouloir
- Идти (идёт) : Aller
- Любить (любит) : Aimer
- Есть (ем) : Manger
- Спать : Dormir
- Читать (читаешь) : Lire
- Пить (пьёшь) : Boire
- Работать (работает) : Travailler
- Купить (купи) : Acheter
"""
)

RU_VOCAB = parse_entries(
    """
- Девочка (devochka) : Femme / Fille
- Мальчик (mal'chik) : Homme
- Ней (ney) : Elle
- Хорошая / Хороший (khoroshaya / khoroshiy) : Bonne / Bon
- Вопрос (vopros) : Question
- Ответ (otvet) : Réponse
- Книга : Livre
- Стол : Table
- Деньги (den'gi) : Argent
- Еда (yeda) : Nourriture
"""
)

RU_PHRASES = parse_entries(
    """
- Мне нужно... (mne nuzhno...) : J'ai besoin de...
- Я не понимаю (ya ne ponimayu) : Je ne comprends pas
- Где туалет? (gde tualet?) : Où sont les toilettes ?
- Сколько это стоит? (skol'ko eto stoit?) : Combien ça coûte ?
- Можно воды? (mozhno vody?) : Puis-je avoir de l'eau ?
- Я изучаю русский язык (izuchayu russkiy) : J'apprends le russe
- Помогите, пожалуйста (pomogite, pozhaluysta) : Aidez-moi, s'il vous plaît
- Это вкусно (eto vkusno) : C'est délicieux
- Я устал (ya ustal) : Je suis fatigué
"""
)

RU_NUMBERS_SIMPLE = parse_entries(
    """
- Один (odin) : Un / Une
- Два (dva) : Deux
- Три (tri) : Trois
- Четыре (chetyre) : Quatre
- Пять (pyat') : Cinq
- Шесть (shest') : Six
- Семь (sem') : Sept
- Восемь (vosem') : Huit
- Девять (devyat') : Neuf
- Десять (desyat') : Dix
"""
)

RU_NUMBERS_EXTENDED = parse_entries(
    """
- Одиннадцать : Onze
- Двенадцать : Douze
- Тринадцать : Treize
- Четырнадцать : Quatorze
- Пятнадцать : Quinze
- Шестнадцать : Seize
- Семнадцать : Dix-sept
- Восемнадцать : Dix-huit
- Девятнадцать : Dix-neuf
- Двадцать (dvadtsat') : Vingt
- Тридцать (tridtsat') : Trente
- Сорок (sorok) : Quarante
- Пятьдесят (pyat'desyat) : Cinquante
- Шестьдесят (shest'desyat) : Soixante
- Семьдесят (sem'desyat) : Soixante-dix
- Восемьдесят (vosem'desyat) : Quatre-vingts
- Девяносто (devyanosto) : Quatre-vingt-dix
- Сто (sto) : Cent
"""
)

RUSSIAN_SECTIONS = [
    {
        "prefix": "ru-salutations",
        "category": "Salutations & politesse (RU)",
        "type": "expression",
        "register": "neutre",
        "usage": "Formule de salutation en russe.",
        "entries": RU_SALUTATIONS,
    },
    {
        "prefix": "ru-courtesy",
        "category": "Expressions de courtoisie (RU)",
        "type": "expression",
        "register": "neutre",
        "usage": "Formule polie pour remercier ou s'excuser.",
        "entries": RU_COURTESY,
    },
    {
        "prefix": "ru-etat",
        "category": "Expressions du quotidien (RU)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression utile pour parler de son état.",
        "entries": RU_STATE,
    },
    {
        "prefix": "ru-identification",
        "category": "Identification (RU)",
        "type": "phrase",
        "register": "neutre",
        "usage": "Phrase pour se présenter ou vérifier la compréhension.",
        "entries": RU_IDENTIFICATION,
    },
    {
        "prefix": "ru-besoins",
        "category": "Besoins immédiats (RU)",
        "type": "phrase",
        "register": "neutre",
        "usage": "Phrase courte pour exprimer un besoin ou demander un lieu.",
        "entries": RU_NEEDS,
    },
    {
        "prefix": "ru-questions",
        "category": "Questions essentielles (RU)",
        "type": "expression",
        "register": "neutre",
        "usage": "Question de base pour entamer une conversation.",
        "entries": RU_QUESTIONS,
    },
    {
        "prefix": "ru-conjunctions",
        "category": "Conjonctions et liaison (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot de liaison pour structurer une phrase.",
        "entries": RU_CONJUNCTIONS,
    },
    {
        "prefix": "ru-time",
        "category": "Expressions de temps (RU)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression temporelle courante.",
        "entries": RU_TIME_EXPRESSIONS,
    },
    {
        "prefix": "ru-adverbes",
        "category": "Adverbes usuels (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Adverbe pour préciser une phrase.",
        "entries": RU_ADVERBS,
    },
    {
        "prefix": "ru-particles",
        "category": "Petits mots (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot-outil indispensable en russe.",
        "entries": RU_PARTICLES,
    },
    {
        "prefix": "ru-verbs",
        "category": "Verbes utiles (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Verbe courant à maîtriser en russe.",
        "entries": RU_VERBS,
    },
    {
        "prefix": "ru-vocabulaire",
        "category": "Vocabulaire essentiel (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nom courant pour décrire objets ou personnes.",
        "entries": RU_VOCAB,
    },
    {
        "prefix": "ru-phrases",
        "category": "Phrases utiles (RU)",
        "type": "phrase",
        "register": "neutre",
        "usage": "Phrase incontournable dans une situation pratique.",
        "entries": RU_PHRASES,
    },
    {
        "prefix": "ru-nombres-simple",
        "category": "Nombres 1 à 10 (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nombre cardinal en russe.",
        "entries": RU_NUMBERS_SIMPLE,
    },
    {
        "prefix": "ru-nombres-avances",
        "category": "Nombres avancés (RU)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nombre supérieur à dix pour compter ou donner un prix.",
        "entries": RU_NUMBERS_EXTENDED,
    },
]

GERMAN_SECTIONS = [
    {
        "prefix": "de-se-presenter",
        "category": "Se présenter (DE)",
        "type": "phrase",
        "register": "neutre",
        "usage": "Phrase pour entamer une présentation personnelle en allemand.",
        "entries": parse_entries(
            """
- Mein Name ist Maxime, und du? : Mon nom est Maxime, et toi ?
- Ich bin 20 Jahre alt, und du, wie alt bist du? : J'ai 20 ans, et toi, quel âge as-tu ?
- Ich lebe in Frankreich und studiere in Castres. Und du? : Je vis en France et j'étudie à Castres. Et toi ?
            """
        ),
    },
    {
        "prefix": "de-phrases-utiles",
        "category": "Phrases utiles (DE)",
        "type": "phrase",
        "register": "neutre",
        "usage": "Question ou réponse de base pour découvrir son interlocuteur.",
        "entries": parse_entries(
            """
- Woher kommst du? : D'où viens-tu ?
- Ich komme aus Frankreich. : Je viens de France.
- Was machst du beruflich? : Que fais-tu dans la vie ?
- Ich bin Student/Studentin. : Je suis étudiant.
- Sprichst du Deutsch? : Parles-tu allemand ?
- Ich spreche ein bisschen Deutsch. : Je parle un peu allemand.
- Was studierst du? : Qu'étudies-tu ?
- Ich studiere Kommunikation. : J'étudie la communication.
            """
        ),
    },
    {
        "prefix": "de-expressions-utiles",
        "category": "Expressions utiles (DE)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression courante pour briser la glace ou parler de ses goûts.",
        "entries": parse_entries(
            """
- Schön, dich kennenzulernen! : Ravi de te rencontrer !
- Wie geht's dir? : Comment vas-tu ?
- Mir geht's gut, danke. Und dir? : Je vais bien, merci. Et toi ?
- Was machst du in deiner Freizeit? : Que fais-tu pendant ton temps libre ?
- Ich mag Sport und Musik. : J'aime le sport et la musique.
- Hast du Hobbys? : As-tu des passe-temps ?
            """
        ),
    },
    {
        "prefix": "de-pronoms",
        "category": "Pronoms & mots clés (DE)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot essentiel pour construire des phrases simples en allemand.",
        "entries": parse_entries(
            """
- Ich : Je
- Du : Tu
- Er/Sie : Il / Elle
- Wir : Nous
- Ihr : Vous
- Sie : Ils / Elles / Vous (formel)
- Ja / Nein : Oui / Non
- Vielleicht : Peut-être
- Danke : Merci
- Bitte : S'il te/vous plaît / De rien
- Entschuldigung : Excuse-moi / Pardon
- Wo? : Où ?
- Wann? : Quand ?
- Warum? : Pourquoi ?
- Was? : Quoi ? / Que ?
            """
        ),
    },
]


ITALIAN_SECTIONS = [
    {
        "prefix": "it-questions",
        "category": "Questions importantes",
        "type": "phrase",
        "register": "neutre",
        "usage": "Question essentielle pour amorcer ou clarifier une conversation du quotidien.",
        "entries": parse_entries(
            """
- Quanti anni hai? → Quel âge as-tu ?
- Dove sei in questo momento? → Où es-tu là maintenant ?
- Dove abiti di solito? → Où habites-tu en général ?
- Di che città sei? → De quelle ville es-tu ?
- Cosa fai nella vita? → Que fais-tu dans la vie ?
- Che lavoro fai? → Tu fais quoi comme travail ?
- Cosa stai facendo adesso? → Qu'est-ce que tu fais là maintenant ?
- Dove vai dopo? → Tu vas où après ?
- A che ora ci vediamo? → À quelle heure on se voit ?
- Dove si trova...? → Où se trouve... ?
- Come posso arrivarci? → Comment puis-je y arriver ?
- C'è un bagno qui vicino? → Il y a des toilettes près d'ici ?
- Che tempo fa oggi? → Quel temps fait-il aujourd'hui ?
- Cosa mi consigli? → Que me conseilles-tu ?
- Mi puoi dare una mano? → Tu peux m'aider ?
- Posso chiederti il tuo numero? → Je peux avoir ton numéro ?
- Hai WhatsApp? → Tu as WhatsApp ?
- Come posso contattarti? → Comment puis-je te contacter ?
- Sei libera stasera? → Tu es libre ce soir ?
            """
        ),
    },
    {
        "prefix": "it-phrases",
        "category": "Phrases italiennes",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression courante pour nuancer, rassurer ou réagir en italien.",
        "entries": parse_entries(
            """
- Non è detto → ce n'est pas sûr
- Mi sa che... → j'ai l'impression que
- Più o meno → plus ou moins
- Va bene / Ci sta → D'accord / ça se tient
- Lo so / Non lo so → Je sais / je ne sais pas
- A dire il vero... → À vrai dire...
- Va tutto bene → Tout va bien
- Mi dispiace → Désolé
- Ho fame / Ho sete → J'ai faim / J'ai soif
- È lontano? → C'est loin ?
- Dai, andiamo! → Allez, on y va
- Mandami un messaggio → Envoie-moi un message
- Vediamo → On va voir
- Ma certo! → Bien sûr
- Non vedo l'ora di andarci → J'ai hâte d'y aller
- Forse ci vediamo domani → On se verra peut-être demain
- Attento! → Fais attention
- Lasciami in pace → Laisse-moi tranquille
- A dopo! → À plus tard
            """
        ),
    },
    {
        "prefix": "it-pronouns",
        "category": "Pronoms et bases",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot indispensable pour construire des phrases simples en italien.",
        "entries": parse_entries(
            """
- Io → je
- Lui / Lei → il / elle
- Chi → qui
- Questo / Questa → ce / cette
- Sai → tu sais
- Puoi → tu peux
- Vuoi → tu veux
- Vai → tu vas
- Lo / La / Li / Le → le / la / les
- Ne → en
- Ci → y / nous
- Me lo / Te la / Ce ne → combinaisons
            """
        ),
    },
    {
        "prefix": "it-liaisons",
        "category": "Mots de liaison",
        "type": "expression",
        "register": "neutre",
        "usage": "Connecteur simple pour articuler les idées dans un échange.",
        "entries": parse_entries(
            """
- Perché → parce que / pourquoi
- Quindi → donc
- Però → mais / cependant
- Anche / Anche se → aussi / même si
- Quando → quand
- Prima / Dopo → avant / après
- Senza → sans
- Ogni → chaque
- Per → pour
- O → ou
- Fino a quando → jusqu'à quand
            """
        ),
    },
    {
        "prefix": "it-connecteurs",
        "category": "Connecteurs",
        "type": "expression",
        "register": "neutre",
        "usage": "Connecteur discursif pour structurer un argument ou un récit.",
        "entries": parse_entries(
            """
- Secondo me → selon moi
- In realtà → en réalité
- Infatti → en effet
- Comunque → de toute façon
- Alla fine → au final
- Da un lato... dall'altro → d'un côté... de l'autre
- Per esempio → par exemple
- Dipende da → ça dépend de
- In pratica → en pratique
- Cioè → c'est-à-dire
            """
        ),
    },
    {
        "prefix": "it-temps-adverbes",
        "category": "Adverbes de temps",
        "type": "expression",
        "register": "neutre",
        "usage": "Repère temporel souvent utilisé dans la conversation italienne.",
        "entries": parse_entries(
            """
- Oggi → aujourd'hui
- Adesso / Ora → maintenant
- Già → déjà
- Fa → il y a (temps passé)
            """
        ),
    },
    {
        "prefix": "it-expression-temps",
        "category": "Expression de temps",
        "type": "expression",
        "register": "neutre",
        "usage": "Indication de moment pour situer une action.",
        "entries": parse_entries(
            """
- La sera → le soir
- Di mattina → le matin
- Di notte → la nuit
- Oggi pomeriggio → cet après-midi
            """
        ),
    },
    {
        "prefix": "it-lieu-direction",
        "category": "Lieu et direction",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot utile pour décrire où l'on se trouve ou où l'on va.",
        "entries": parse_entries(
            """
- Qui → ici
- Lì / Là → là-bas
- Fuori → dehors
- Dentro → dedans
- Giù → en bas
- Vicino → près de
            """
        ),
    },
    {
        "prefix": "it-verbes",
        "category": "Verbes utiles (IT)",
        "type": "mot",
        "register": "neutre",
        "usage": "Verbe de base indispensable pour les actions quotidiennes.",
        "entries": parse_entries(
            """
- Essere → être
- Avere → avoir
- Fare → faire
- Andare → aller
- Sapere → savoir
- Potere → pouvoir
- Dovere → devoir
- Volere → vouloir
- Chiedere → demander
- Diventare → devenir
- Girare → tourner
- Spiegare → expliquer
- Imparare → apprendre
- Riuscire a → réussir à
- Succedere → se passer
- Decidere → décider
            """
        ),
    },
    {
        "prefix": "it-verbes-conjugues",
        "category": "Verbes conjugués",
        "type": "mot",
        "register": "neutre",
        "usage": "Forme conjuguée courante entendue dans la conversation.",
        "entries": parse_entries(
            """
- Ho → j'ai
- Sta → il/elle est (temporairement)
- Siamo → nous sommes
- Abbiamo → nous avons
- Possiamo → nous pouvons
- Dimmi → dis-moi
            """
        ),
    },
    {
        "prefix": "it-vocabulaire",
        "category": "Vocabulaire utile (IT)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nom ou adjectif fréquent pour décrire une situation simple.",
        "entries": parse_entries(
            """
- Qualcuno → Quelqu'un
- Soldi → Argent
- In giro → Partout / Un tour
- Veloce → Rapide
- Pieno → Plein
            """
        ),
    },
    {
        "prefix": "it-familiers",
        "category": "Mots familiers (IT)",
        "type": "expression",
        "register": "familier",
        "usage": "Expression familière utilisée entre proches ou amis.",
        "entries": parse_entries(
            """
- Dai! → allez
- Basta! → ça suffit
- Che cavolo! → c'est quoi ce bordel
- Che figo! → trop cool
- Non me ne frega niente → je m'en fous
- Che ne so → Je ne sais pas
- Figurati → T'inquiète
- Che palle! → Quelle galère !
- Fai schifo → Tu pues.
            """
        ),
    },
]

PORTUGUESE_SECTIONS = [
    {
        "prefix": "pt-salutations",
        "category": "Salutations et politesses (PT)",
        "type": "expression",
        "register": "neutre",
        "usage": "Formule de politesse de base pour saluer ou prendre congé en portugais.",
        "entries": parse_entries(
            """
* Bom dia! : Bonjour
* Como vai? : Tu vas bien ?
* Muito bem, obrigado(a), e você? : Très bien, merci, et vous ?
* Desculpe : Pardon
* Com licença : Excusez-moi
* Prazer em conhecê-lo : Enchanté
* Até logo : À plus tard
* Até amanhã : À demain
            """
        ),
    },
    {
        "prefix": "pt-communication",
        "category": "Communication courante (PT)",
        "type": "phrase",
        "register": "neutre",
        "usage": "Phrase utile pour demander des informations simples en portugais.",
        "entries": parse_entries(
            """
* Você fala inglês? : Tu parles anglais ?
* Que horas são? : Il est quelle heure ?
* Estou aprendendo português : J'apprends le portugais
* Pode me ajudar? : Pouvez-vous m'aider ?
* Onde fica...? : Où se trouve...
            """
        ),
    },
    {
        "prefix": "pt-deplacements",
        "category": "Déplacements et lieux (PT)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot-clé pour se repérer dans les transports ou en ville.",
        "entries": parse_entries(
            """
* Estação : Gare
* Bilhete : Billet
* Carro : Voiture
* Ônibus : Bus
* Praça : Place
            """
        ),
    },
    {
        "prefix": "pt-objets",
        "category": "Objets du quotidien (PT)",
        "type": "mot",
        "register": "neutre",
        "usage": "Nom très courant pour parler d'objets ou de pièces.",
        "entries": parse_entries(
            """
* Quarto : Chambre
* Janela : Fenêtre
* Chave : Clé
* Cadeira : Chaise
* Toalha : Serviette
            """
        ),
    },
    {
        "prefix": "pt-besoins",
        "category": "Besoins et sécurité (PT)",
        "type": "expression",
        "register": "neutre",
        "usage": "Expression essentielle pour exprimer un besoin ou demander de l'aide.",
        "entries": parse_entries(
            """
* Eu preciso : J'ai besoin
* Perigo : Danger
* Socorro! : À l'aide !
* Ajuda : Aide
* Estou perdido : Je suis perdu
* Tenho fome : J'ai faim
* Tenho sede : J'ai soif
* Estou doente : Je suis malade
            """
        ),
    },
    {
        "prefix": "pt-grammaire",
        "category": "Mots essentiels (PT)",
        "type": "mot",
        "register": "neutre",
        "usage": "Mot grammatical ou de vocabulaire de base à connaître en priorité.",
        "entries": parse_entries(
            """
* Eu sou : Je suis
* Tenho : J'ai
* E : Et
* O : Le
* Uma : Une
* Feira : Jour (utilisé pour les jours de la semaine, ex. segunda-feira = lundi)
* Sim : Oui
* Não : Non
* Talvez : Peut-être
* Agora : Maintenant
* Depois : Après
* Ontem : Hier
* Hoje : Aujourd'hui
* Amanhã : Demain
* Às vezes : Parfois
* Ali : Là
* Lá : Là-bas
            """
        ),
    },
]


def main() -> None:
    extend_with_sections(ENGLISH_SECTIONS, "en")
    extend_with_sections(ITALIAN_SECTIONS, "it")
    extend_with_sections(PORTUGUESE_SECTIONS, "pt")
    extend_with_sections(RUSSIAN_SECTIONS, "ru")
    extend_with_sections(GERMAN_SECTIONS, "de")
    output = Path("src/data/dataset.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8") as fh:
        json.dump(dataset, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
