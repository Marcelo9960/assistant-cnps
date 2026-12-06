from backend.rag_service import (
    DATA_DIR,
    ingest_pdf,
    vector_store,
)


DOCUMENTS = {
    # Immatriculation et gestion des travailleurs
    "immatriculation-liste-pieces.pdf": {
        "title": "Pièces à fournir pour l'immatriculation",
        "category": "Immatriculation et gestion des travailleurs",
        "subcategory": "Immatriculation",
    },
    "immatriculation-declaration-employeur.pdf": {
        "title": "Déclaration aux fins d'immatriculation de l'employeur",
        "category": "Immatriculation et gestion des travailleurs",
        "subcategory": "Immatriculation",
    },
    "immatriculation-etat-recensement-salaries.pdf": {
        "title": "État de recensement des salariés",
        "category": "Immatriculation et gestion des travailleurs",
        "subcategory": "Gestion des salariés",
    },
    "travailleur-declaration-embauche-modification-cessation.pdf": {
        "title": "Déclaration du travailleur ou de la travailleuse salariée",
        "category": "Immatriculation et gestion des travailleurs",
        "subcategory": "Gestion des salariés",
    },
    "employeur-declaration-cessation-activite.pdf": {
        "title": "Déclaration de cessation d'activité de l'employeur",
        "category": "Immatriculation et gestion des travailleurs",
        "subcategory": "Cessation d'activité",
    },
    "salarie-declaration-cessation-emploi.pdf": {
        "title": "Déclaration de cessation d'emploi du salarié",
        "category": "Immatriculation et gestion des travailleurs",
        "subcategory": "Cessation d'emploi",
    },

    # Cotisations et salaires
    "cotisations-appel-mensuel.pdf": {
        "title": "Appel de cotisation mensuel",
        "category": "Cotisations et déclarations de salaires",
        "subcategory": "Appel de cotisation",
    },
    "cotisations-appel-trimestriel.pdf": {
        "title": "Appel de cotisation trimestriel",
        "category": "Cotisations et déclarations de salaires",
        "subcategory": "Appel de cotisation",
    },
    "cotisations-declaration-annuelle-salaires-dasc.pdf": {
        "title": "Déclaration annuelle des salaires et des cotisations",
        "category": "Cotisations et déclarations de salaires",
        "subcategory": "DASC",
    },
    "cotisations-declaration-individuelle-salaires-disa.pdf": {
        "title": "Déclaration individuelle des salaires annuels",
        "category": "Cotisations et déclarations de salaires",
        "subcategory": "DISA",
    },

    # Prestations familiales
    "prestations-familiales-demande.pdf": {
        "title": "Demande de prestations familiales",
        "category": "Prestations familiales et assurance maternité",
        "subcategory": "Prestations familiales",
    },
    "prestations-familiales-liste-pieces.pdf": {
        "title": "Pièces à fournir pour les prestations familiales",
        "category": "Prestations familiales et assurance maternité",
        "subcategory": "Prestations familiales",
    },
    "prestations-familiales-declaration-membres-famille.pdf": {
        "title": "Déclaration des membres de la famille",
        "category": "Prestations familiales et assurance maternité",
        "subcategory": "Prestations familiales",
    },

    # Assurance maternité
    "assurance-maternite-demande.pdf": {
        "title": "Demande d'assurance maternité",
        "category": "Prestations familiales et assurance maternité",
        "subcategory": "Assurance maternité",
    },
    "assurance-maternite-liste-pieces.pdf": {
        "title": "Pièces à fournir pour l'assurance maternité",
        "category": "Prestations familiales et assurance maternité",
        "subcategory": "Assurance maternité",
    },
    "assurance-maternite-remboursement-frais-medicaux.pdf": {
        "title": (
            "Remboursement des frais médicaux et "
            "pharmaceutiques de maternité"
        ),
        "category": "Prestations familiales et assurance maternité",
        "subcategory": "Frais médicaux de maternité",
    },

    # Retraite et assurance vieillesse
    "retraite-demande-liquidation-pension.pdf": {
        "title": "Demande de liquidation de la pension de retraite",
        "category": "Retraite et assurance vieillesse",
        "subcategory": "Pension de retraite",
    },
    "retraite-liste-pieces-assurance-vieillesse.pdf": {
        "title": "Pièces à fournir pour l'assurance vieillesse",
        "category": "Retraite et assurance vieillesse",
        "subcategory": "Assurance vieillesse",
    },
    "retraite-demande-pension-conjoint-survivant.pdf": {
        "title": "Demande de pension de conjoint survivant",
        "category": "Retraite et assurance vieillesse",
        "subcategory": "Pension de survivant",
    },
    "retraite-demande-pension-orphelin.pdf": {
        "title": "Demande de pension d'orphelin",
        "category": "Retraite et assurance vieillesse",
        "subcategory": "Pension d'orphelin",
    },
    "retraite-releve-nominatif-salaires.pdf": {
        "title": "Relevé nominatif des salaires",
        "category": "Retraite et assurance vieillesse",
        "subcategory": "Justificatifs de salaires",
    },
    "prestations-transfert-changement-agence.pdf": {
        "title": "Transfert de prestations ou changement d'agence",
        "category": "Retraite et assurance vieillesse",
        "subcategory": "Transfert de prestations",
    },

    # AT/MP : formulaires
    "atmp-liste-pieces-dossier.pdf": {
        "title": "Pièces à fournir pour un dossier AT/MP",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Constitution du dossier",
    },
    "accident-travail-declaration.pdf": {
        "title": "Déclaration d'accident du travail",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Accident du travail",
    },
    "maladie-professionnelle-declaration.pdf": {
        "title": "Déclaration de maladie professionnelle",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Maladie professionnelle",
    },
    "atmp-certificat-medical.pdf": {
        "title": "Certificat médical AT/MP",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Suivi médical",
    },
    "atmp-attestation-reprise-travail.pdf": {
        "title": "Attestation de reprise du travail",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Reprise du travail",
    },
    "accident-trajet-questionnaire.pdf": {
        "title": "Questionnaire relatif à un accident de trajet",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Accident de trajet",
    },

    # AT/MP : guides
    "accident-travail-guide-employeur.pdf": {
        "title": "Accident du travail - démarches de l'employeur",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Guide employeur",
    },
    "accident-travail-guide-victime.pdf": {
        "title": "Accident du travail - démarches de la victime",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Guide victime",
    },
    "maladie-professionnelle-guide-employeur.pdf": {
        "title": "Maladie professionnelle - démarches de l'employeur",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Guide employeur",
    },
    "maladie-professionnelle-guide-assure.pdf": {
        "title": "Maladie professionnelle - démarches de l'assuré",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Guide assuré",
    },

    # AT/MP : structures conventionnées
    "atmp-structures-conventionnees-abidjan-2025.pdf": {
        "title": "Structures conventionnées AT/MP 2025 - Abidjan",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Structures conventionnées",
    },
    "atmp-structures-conventionnees-interieur-2025.pdf": {
        "title": (
            "Structures conventionnées AT/MP 2025 - "
            "Intérieur du pays"
        ),
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Structures conventionnées",
    },

    # AT/MP : frais de séjour et transport
    "atmp-frais-sejour-cas-1.pdf": {
        "title": "Frais de séjour - cas 1",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Frais de séjour",
    },
    "atmp-frais-sejour-cas-2.pdf": {
        "title": "Frais de séjour - cas 2",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Frais de séjour",
    },
    "atmp-frais-sejour-cas-3.pdf": {
        "title": "Frais de séjour - cas 3",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Frais de séjour",
    },
    "atmp-remboursement-transport.pdf": {
        "title": "Fiche de dépôt pour le remboursement du transport",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Remboursement du transport",
    },

    # AT/MP : rente et prêt
    "atmp-releve-salaire-calcul-rente.pdf": {
        "title": "Relevé de salaire pour le calcul de la rente",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Calcul de la rente",
    },
    "atmp-demande-pret-scolaire.pdf": {
        "title": "Demande de prêt scolaire AT",
        "category": "Accidents du travail et maladies professionnelles",
        "subcategory": "Prêt scolaire",
    },
}


def verify_documents() -> list[str]:
    missing_files = []

    for filename in DOCUMENTS:
        pdf_path = DATA_DIR / filename

        if not pdf_path.exists():
            missing_files.append(filename)

    return missing_files


def clear_collection() -> int:
    existing_data = vector_store._collection.get(
        include=[],
    )

    existing_ids = existing_data.get(
        "ids",
        [],
    )

    if not existing_ids:
        return 0

    batch_size = 5000

    for start in range(
        0,
        len(existing_ids),
        batch_size,
    ):
        batch_ids = existing_ids[
            start:start + batch_size
        ]

        vector_store._collection.delete(
            ids=batch_ids,
        )

    return len(existing_ids)


def ingest_all_documents() -> None:
    missing_files = verify_documents()

    if missing_files:
        print()
        print("INGESTION ANNULEE")
        print(
            "Les fichiers suivants sont absents "
            "du dossier data :"
        )

        for filename in missing_files:
            print(f"  - {filename}")

        print()
        print(
            "Ajoutez ou corrigez ces fichiers avant "
            "de relancer le script."
        )

        return

    pdf_files = {
        pdf_path.name
        for pdf_path in DATA_DIR.glob("*.pdf")
    }

    ignored_files = sorted(
        pdf_files.difference(DOCUMENTS)
    )

    print()
    print(
        f"{len(DOCUMENTS)} documents sont prêts "
        "à être ingérés."
    )

    if ignored_files:
        print()
        print(
            "Les fichiers PDF suivants ne sont pas "
            "répertoriés et seront ignorés :"
        )

        for filename in ignored_files:
            print(f"  - {filename}")

    print()
    print("Suppression des anciens chunks...")

    deleted_chunks = clear_collection()

    print(
        f"{deleted_chunks} ancien(s) chunk(s) supprimé(s)."
    )
    print()

    total_documents = len(DOCUMENTS)
    total_chunks = 0

    for index, (filename, metadata) in enumerate(
        DOCUMENTS.items(),
        start=1,
    ):
        pdf_path = DATA_DIR / filename

        print(
            f"[{index}/{total_documents}] "
            f"Ingestion de {filename}"
        )

        result = ingest_pdf(
            pdf_path=pdf_path,
            title=metadata["title"],
            category=metadata["category"],
            subcategory=metadata["subcategory"],
        )

        chunks_added = result.get(
            "chunks_added",
            0,
        )

        total_chunks += chunks_added

        print(
            f"    {chunks_added} chunk(s) ajouté(s)."
        )

    print()
    print("INGESTION TERMINEE")
    print(
        f"Documents ingérés : {total_documents}"
    )
    print(
        f"Chunks ajoutés : {total_chunks}"
    )
    print('op'
        "Total présent dans ChromaDB : "
        f"{vector_store._collection.count()}"
    )


if __name__ == "__main__":
    ingest_all_documents()