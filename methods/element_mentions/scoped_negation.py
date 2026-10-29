"""Local grammatical absence scope; independent of class, region and model."""
import re
NEGFLAGS={'local_negation','existential_negation','near_absence'}
CUE=re.compile(r'\b(no|neither|nor|without|not|never|lack\w*|absen\w*|hardly|barely|free)\b',re.I)
NOUN={'NOUN','PROPN'}
def determiner(node):
    return next((c for c in node.children if c.lower_ in {'no','neither'}),None)
def near(doc,marker):
    text=doc[max(marker.sent.start,marker.i-3):marker.i+2].text.lower()
    return bool(re.search(r'(?:almost|virtually|nearly|practically)\s+no|little\s+to\s+no|hardly\s+any|barely\s+any',text))
def qualified_absence(doc,node):
    text=doc[max(node.sent.start,node.i-4):node.i+1].text.lower()
    return bool(re.search(r'\b(almost|nearly|virtually|largely|mostly|practically|relatively)\b',text))
def negative(node):
    if re.search(r'\bnot\s+only\b',node.sent.text.lower()):return False
    return any(c.dep_=='neg' or c.lower_ in {'not','never'} for c in node.children)
def noun_chain(t):
    chain=[t]
    while True:
        n=chain[-1];h=n.head
        if h in chain or h.pos_ not in NOUN:break
        if n.dep_ in {'compound','flat','fixed'} and n.pos_ in NOUN:
            chain.append(h);continue
        if n.dep_=='conj':
            between=n.doc[min(n.i,h.i):max(n.i,h.i)+1]
            if any(w.lower_ in {'but','yet','except'} for w in between):break
            # An affirmative determiner/quantifier starts an independently scoped conjunct.
            if any(c.dep_ in {'det','nummod'} and c.lower_ not in {'no','neither','any'} for c in n.children):break
            # A weak quantity on the first item does not scope over an independently
            # described, comma-separated item: barely any vehicles, trimmed verges.
            mark=next((c for c in h.children if c.lower_ in {'no','neither','any'}),None)
            if mark is not None and near(n.doc,mark) and any(w.text==',' for w in between) and not any(w.lower_=='or' for w in between) and any(c.dep_=='amod' for c in n.children):break
            chain.append(h);continue
        break
    return chain
def scope(doc,start,end):
    span=doc[start:end];t=span.root;chain=noun_chain(t)
    # A postnominal -free adjective negates the named object, not the street it modifies.
    after=doc[end:min(len(doc),end+3)].text.lower()
    if re.match(r'^\s*[-–—]\s*free\b',after):
        return ('unresolved' if qualified_absence(doc,t) else 'absent'),'object_free',span.text
    for node in chain:
        mark=determiner(node)
        if mark is not None:
            return ('unresolved' if near(doc,mark) else 'absent'),'nominal_negation',doc[min(mark.i,start):max(node.i+1,end)].text
        # Hardly/barely any is a hedge, not a categorical absence assertion.
        left=doc[max(node.sent.start,node.i-5):node.i+1].text.lower()
        if any(c.lower_=='any' for c in node.children) and re.search(r'(?:hardly|barely)\s+any\b',left):
            return 'unresolved','near_absence',left
        h=node.head
        if h.lemma_.lower()=='without' and h.pos_=='ADP':return 'absent','without_scope',h.text
        if h.lower_=='of' and h.head.lemma_.lower() in {'lack','absence'}:
            carrier=h.head
            if determiner(carrier) is None and not negative(carrier):return 'absent','absence_of',carrier.text
        if h.lower_=='of' and h.head.lemma_.lower() in {'sign','trace','evidence','indication'}:
            mark=determiner(h.head)
            if mark is not None:return ('unresolved' if near(doc,mark) else 'absent'),'no_evidence_of',h.head.text
        if h.lower_=='of' and h.head.lemma_.lower()=='free':
            return ('unresolved' if qualified_absence(doc,h.head) else 'absent'),'free_of',h.head.text
        if h.lemma_.lower()=='lack' and h.pos_ in {'VERB','AUX'} and node.dep_ in {'dobj','obj','attr','pobj'} and not negative(h):
            return 'absent','lacks_object',h.text
        if h.lemma_.lower() in {'absent','missing'} and node.dep_ in {'nsubj','nsubjpass'} and not negative(h):
            return ('unresolved' if qualified_absence(doc,h) else 'absent'),'absent_predicate',h.text
        if h.pos_ in {'VERB','AUX'} and node.dep_ in {'nsubj','nsubjpass','dobj','obj','attr'}:
            if h.lemma_.lower() in {'be','see','show','appear','spot','find'} and negative(h):return 'absent','negative_predicate',h.text
            if h.lemma_.lower()=='be' and any(c.lemma_.lower() in {'absent','missing'} for c in h.children) and not negative(h):
                adj=next(c for c in h.children if c.lemma_.lower() in {'absent','missing'})
                return ('unresolved' if qualified_absence(doc,adj) else 'absent'),'absent_predicate',h.text
    return None,None,None
