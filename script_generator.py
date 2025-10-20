"""
Script Generator - Genera copioni/narrative per video
"""

import random

class ScriptGenerator:
    """
    Genera script/copioni per video promozionali
    """

    def __init__(self):
        self.templates = {
            'promozionale': self._template_promozionale,
            'presentazione_prodotto': self._template_presentazione,
            'catalogo': self._template_catalogo,
            'offerta': self._template_offerta,
            'testimonianza': self._template_testimonianza,
            'tecnico': self._template_tecnico,
        }

    def generate_script(self, products, template_type='promozionale', company_info=None):
        """
        Genera uno script basato sui prodotti e template scelto
        """
        if template_type not in self.templates:
            template_type = 'promozionale'

        generator_func = self.templates[template_type]
        script = generator_func(products, company_info or {})

        return script

    def _template_promozionale(self, products, info):
        """
        Template per video promozionale generico
        """
        script_parts = []

        # Intro
        intros = [
            "Benvenuti in MayerMoover, il vostro partner di fiducia per soluzioni di movimentazione industriale.",
            "Scopri MayerMoover: innovazione e qualità nella movimentazione industriale.",
            "MayerMoover: da anni al vostro servizio con le migliori soluzioni per la logistica industriale.",
            "Affidatevi a MayerMoover per tutte le vostre esigenze di movimentazione merci.",
        ]
        script_parts.append(random.choice(intros))

        # Presentazione prodotti
        if len(products) == 1:
            script_parts.append(f"Oggi vi presentiamo {products[0]}, "
                              "un prodotto che rappresenta l'eccellenza nel settore.")
        elif len(products) > 1:
            products_list = ", ".join(products[:-1]) + f" e {products[-1]}"
            script_parts.append(f"Oggi vi presentiamo la nostra gamma: {products_list}.")

        # Caratteristiche
        features = [
            "Progettati con tecnologia all'avanguardia e materiali di prima qualità.",
            "Certificati secondo le normative europee più rigorose per garantire massima sicurezza.",
            "Ogni prodotto è testato per offrire prestazioni eccezionali e durabilità nel tempo.",
            "Affidabili, efficienti e progettati per aumentare la produttività della vostra azienda.",
        ]
        script_parts.append(random.choice(features))

        # Call to action
        ctas = [
            "Contattaci oggi stesso per una consulenza gratuita e scopri la soluzione perfetta per le tue esigenze!",
            "Visita il nostro sito mayermoover.com per maggiori informazioni e richiedi un preventivo personalizzato.",
            "Non aspettare! Chiama subito i nostri esperti per trovare la soluzione ideale per la tua azienda.",
            "Affidati all'esperienza MayerMoover. Contattaci per scoprire le nostre offerte esclusive!",
        ]
        script_parts.append(random.choice(ctas))

        return "\n\n".join(script_parts)

    def _template_presentazione(self, products, info):
        """
        Template per presentazione dettagliata prodotto singolo
        """
        script_parts = []

        # Intro
        script_parts.append("Benvenuti! Oggi vi presentiamo un prodotto straordinario.")

        # Prodotto principale
        main_product = products[0] if products else "il nostro prodotto di punta"

        script_parts.append(
            f"Vi presentiamo {main_product}: "
            "la soluzione che stavate cercando per ottimizzare le vostre operazioni di movimentazione."
        )

        # Caratteristiche tecniche
        script_parts.append(
            "Questo prodotto si distingue per le sue caratteristiche tecniche innovative: "
            "alta capacità di carico, design ergonomico, "
            "sistemi di sicurezza avanzati e consumi energetici ridotti."
        )

        # Vantaggi
        script_parts.append(
            "I vantaggi? Maggiore produttività, riduzione dei tempi di lavoro, "
            "abbattimento dei costi operativi e massima sicurezza per gli operatori."
        )

        # Applicazioni
        script_parts.append(
            "Ideale per magazzini, centri logistici, industrie manifatturiere "
            "e qualsiasi ambiente che richieda movimentazione professionale."
        )

        # Chiusura
        script_parts.append(
            "Contatta MayerMoover per ricevere maggiori informazioni tecniche, "
            "una dimostrazione pratica o un preventivo personalizzato. "
            "I nostri esperti sono a vostra disposizione!"
        )

        return "\n\n".join(script_parts)

    def _template_catalogo(self, products, info):
        """
        Template per presentazione catalogo con più prodotti
        """
        script_parts = []

        # Intro
        script_parts.append(
            "Benvenuti nel mondo MayerMoover! "
            "Scoprite la nostra gamma completa di soluzioni per la movimentazione industriale."
        )

        # Elenco prodotti
        if products:
            script_parts.append("La nostra offerta comprende:")
            for i, product in enumerate(products, 1):
                script_parts.append(
                    f"{product.capitalize()}: soluzione professionale "
                    f"per le vostre esigenze specifiche."
                )

        # Caratteristiche comuni
        script_parts.append(
            "Tutti i nostri prodotti condividono gli stessi standard di eccellenza: "
            "qualità costruttiva superiore, certificazioni internazionali, "
            "assistenza post-vendita dedicata e garanzia estesa."
        )

        # Personalizzazione
        script_parts.append(
            "Ogni soluzione può essere personalizzata in base alle vostre necessità specifiche: "
            "configurazioni su misura, accessori dedicati e training per gli operatori."
        )

        # Call to action
        script_parts.append(
            "Scaricate il nostro catalogo completo su mayermoover.com "
            "o contattate i nostri specialisti per una consulenza personalizzata. "
            "Troviamo insieme la soluzione perfetta per voi!"
        )

        return "\n\n".join(script_parts)

    def _template_offerta(self, products, info):
        """
        Template per video di offerta/promozione
        """
        script_parts = []

        # Intro urgente
        script_parts.append(
            "Attenzione! Offerta speciale MayerMoover! "
            "Un'occasione unica che non potete lasciarvi sfuggire!"
        )

        # Prodotti in offerta
        if products:
            if len(products) == 1:
                script_parts.append(
                    f"Per un periodo limitato, {products[0]} a condizioni eccezionali!"
                )
            else:
                script_parts.append(
                    f"Sconti straordinari su tutta la gamma: "
                    f"{', '.join(products)}!"
                )

        # Vantaggi offerta
        script_parts.append(
            "Approfittate di: prezzi scontati, finanziamenti agevolati, "
            "consegna rapida e assistenza gratuita per il primo anno!"
        )

        # Urgenza
        script_parts.append(
            "Ma attenzione: questa offerta è valida solo per poco tempo! "
            "I posti disponibili sono limitati!"
        )

        # Call to action forte
        script_parts.append(
            "Non aspettate! Chiamate subito il numero dedicato "
            "o visitate il nostro sito mayermoover.com. "
            "I nostri operatori sono pronti a rispondere alle vostre domande "
            "e a riservarvi la vostra soluzione a prezzo speciale!"
        )

        return "\n\n".join(script_parts)

    def _template_testimonianza(self, products, info):
        """
        Template stile testimonianza/caso di successo
        """
        script_parts = []

        # Intro
        script_parts.append(
            "In MayerMoover, la soddisfazione dei nostri clienti è la nostra priorità. "
            "Ecco perché migliaia di aziende si affidano a noi ogni giorno."
        )

        # Problema/Soluzione
        script_parts.append(
            "Molte aziende affrontano sfide quotidiane nella movimentazione: "
            "tempi lunghi, costi elevati, problemi di sicurezza. "
            "Le nostre soluzioni sono progettate proprio per risolvere questi problemi."
        )

        # Prodotti come soluzione
        if products:
            script_parts.append(
                f"Con {', '.join(products)}, "
                "i nostri clienti hanno registrato aumenti di produttività fino al 40%, "
                "riduzione dei costi operativi e zero incidenti sul lavoro."
            )

        # Risultati
        script_parts.append(
            "I risultati parlano chiaro: "
            "operazioni più veloci, magazzini più efficienti, "
            "personale più soddisfatto e ROI garantito in pochi mesi."
        )

        # Invito
        script_parts.append(
            "Anche voi potete ottenere questi risultati! "
            "Contattate MayerMoover per scoprire come possiamo aiutare "
            "la vostra azienda a crescere e migliorare. "
            "La prima consulenza è sempre gratuita!"
        )

        return "\n\n".join(script_parts)

    def _template_tecnico(self, products, info):
        """
        Template con focus tecnico/specifico
        """
        script_parts = []

        # Intro tecnica
        script_parts.append(
            "MayerMoover: innovazione tecnologica al servizio della movimentazione industriale. "
            "Scoprite le caratteristiche tecniche dei nostri prodotti."
        )

        # Specifiche tecniche generiche
        if products:
            main_product = products[0]
            script_parts.append(
                f"{main_product.capitalize()}: "
                "progettato con tecnologie all'avanguardia. "
                "Motori elettrici ad alta efficienza, "
                "sistemi di controllo computerizzati, "
                "struttura in acciaio ad alta resistenza."
            )

        # Prestazioni
        script_parts.append(
            "Prestazioni superiori: "
            "capacità di carico ottimizzata, velocità di sollevamento regolabile, "
            "raggio di sterzata ridotto per massima manovrabilità. "
            "Batterie al litio con autonomia estesa e ricarica rapida."
        )

        # Sicurezza
        script_parts.append(
            "Sicurezza certificata: "
            "sistemi anti-ribaltamento, freni automatici di emergenza, "
            "sensori di prossimità, allarmi sonori e luminosi. "
            "Conformità alle normative CE e certificazioni ISO."
        )

        # Manutenzione
        script_parts.append(
            "Manutenzione semplificata: "
            "diagnostica integrata, accesso facilitato ai componenti, "
            "ricambi originali sempre disponibili. "
            "Assistenza tecnica specializzata su tutto il territorio."
        )

        # Chiusura
        script_parts.append(
            "Per schede tecniche dettagliate, manuali d'uso e specifiche complete, "
            "visitate mayermoover.com o richiedete una consulenza tecnica ai nostri ingegneri. "
            "Siamo qui per supportarvi!"
        )

        return "\n\n".join(script_parts)

    def get_templates_list(self):
        """
        Ritorna la lista dei template disponibili
        """
        return {
            'promozionale': 'Video Promozionale Generico',
            'presentazione_prodotto': 'Presentazione Prodotto Dettagliata',
            'catalogo': 'Presentazione Catalogo',
            'offerta': 'Offerta Speciale/Promozione',
            'testimonianza': 'Testimonianza/Caso di Successo',
            'tecnico': 'Specifiche Tecniche',
        }

    def generate_custom_script(self, products, tone='professionale', duration='medio'):
        """
        Genera script personalizzato basato su tono e durata
        """
        # Durata approssimativa (parole al minuto ~150)
        word_limits = {
            'breve': 75,    # ~30 secondi
            'medio': 150,   # ~60 secondi
            'lungo': 300,   # ~2 minuti
        }

        limit = word_limits.get(duration, 150)

        # Genera script base
        script = self.generate_script(products, 'promozionale')

        # Adatta tono
        if tone == 'informale':
            script = script.replace('vi presentiamo', 'vi mostriamo')
            script = script.replace('Affidatevi', 'Provate')
            script = script.replace('vostre esigenze', 'quello che cercate')

        elif tone == 'tecnico':
            script = self.generate_script(products, 'tecnico')

        elif tone == 'vendita':
            script = self.generate_script(products, 'offerta')

        # Tronca se necessario
        words = script.split()
        if len(words) > limit:
            script = ' '.join(words[:limit]) + '...'

        return script
