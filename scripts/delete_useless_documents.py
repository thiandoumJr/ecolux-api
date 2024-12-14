from recherches.models import (Document)
from requests.exceptions import ConnectionError, HTTPError


def delete_orphan_documents():
    docsToDelete = Document.objects.filter(epreuve=None, proposition_epreuve=None)
    print(str(len(docsToDelete.all())) + " docs To Delete")
    for doc in docsToDelete.all():
        doc.delete()


def run():
    print('okay')
    delete_orphan_documents()
    print('docs deleted!')