import html, json, re
from pathlib import Path
import pandas as pd
import streamlit as st
from search_engine import MedicalSearchEngine

ROOT=Path(__file__).resolve().parent
INDEX=ROOT/'index'
st.set_page_config(page_title='MedSearch | Recherche médicale',page_icon='🩺',layout='wide',initial_sidebar_state='expanded')
css=ROOT/'style.css'
if css.exists(): st.markdown(f'<style>{css.read_text(encoding="utf-8")}</style>',unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="brand"><div class="brand-mark">🫀</div><div class="brand-name">Med<span>Search</span></div><div class="brand-sub">Recherche intelligente<br>en médecine</div></div>',unsafe_allow_html=True)
    page=st.radio('Navigation',['⌂  Accueil','ⓘ  À propos'],label_visibility='collapsed')
    st.markdown('<div class="sidebar-quote">🩺<br><br>« Une meilleure information<br>pour une meilleure santé »<br><br><span style="color:#7ea4ff">〰〰〰〰〰〰</span></div>',unsafe_allow_html=True)

required=['index.json','docs.csv','stats.json','vocab.csv']
missing=[x for x in required if not (INDEX/x).exists()]
@st.cache_resource
def load_engine(): return MedicalSearchEngine()
engine=None
if not missing:
    try: engine=load_engine()
    except Exception as e: st.error(f'Impossible de charger le moteur : {e}')

def corpus_stats():
    s=json.loads((INDEX/'stats.json').read_text(encoding='utf-8'))
    return int(s.get('n_docs',0)),len(pd.read_csv(INDEX/'vocab.csv')),s

def stat(icon,value,label,tint):
    st.markdown(f'<div class="stat-card"><div class="stat-icon" style="background:{tint}">{icon}</div><div><div class="stat-value">{value}</div><div class="stat-label">{label}</div></div></div>',unsafe_allow_html=True)

def excerpt_html(text,terms):
    safe=html.escape(str(text))
    for term in sorted(set(terms),key=len,reverse=True):
        if len(term)>1: safe=re.sub(re.escape(html.escape(term)),lambda m:f'<mark>{m.group(0)}</mark>',safe,flags=re.I)
    return safe

def show_results(results,terms):
    st.markdown(f'<div class="section-title">▥ &nbsp; Résultats de recherche <span style="float:right;font-size:13px;color:#607294;font-weight:500">{len(results)} résultat(s)</span></div>',unsafe_allow_html=True)
    if not results:
        st.markdown('<div class="empty-state"><div style="font-size:34px">🔎</div><b>Aucun document pertinent trouvé</b><br>Essayez d’autres mots-clés médicaux.</div>',unsafe_allow_html=True); return
    for i,r in enumerate(results,1):
        title=html.escape(str(r.get('titre',r.get('doc_id','Document')))); did=str(r.get('doc_id','')); score=float(r.get('score',0))
        st.markdown(f'<div class="result-wrap"><div style="display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap"><span class="doc-tag">DOCUMENT #{i}</span><span class="score-pill">★ &nbsp; Score BM25 : {score:.4f}</span></div><div class="result-title">{title}</div><div class="excerpt">{excerpt_html(r.get("extrait",""),terms)}</div><div class="result-meta">▣ &nbsp; ID : {html.escape(did)} &nbsp; · &nbsp; Réanimation &nbsp; · &nbsp; Recherche documentaire</div></div>',unsafe_allow_html=True)
        with st.expander('Voir le document complet'):
            row=engine.docs[engine.docs.doc_id.astype(str)==did]
            st.write(str(row.iloc[0].get('texte','')) if not row.empty else r.get('extrait',''))

if page.startswith('⌂'):
    st.markdown('<div class="topline"><span><i class="online-dot"></i>Système prêt</span><span>│</span><span>🗓 Recherche documentaire</span></div>',unsafe_allow_html=True)
    st.markdown('<div class="hero"><div class="hero-accent"></div><h1>Moteur de Recherche<br>Médicale Intelligent</h1><p>Trouvez rapidement les informations pertinentes sur la <b>ventilation mécanique</b> et les soins en réanimation.</p><div class="hero-art">🫁</div></div>',unsafe_allow_html=True)
    st.markdown('<div class="search-panel"><div class="section-title">🔍 &nbsp; Votre recherche</div>',unsafe_allow_html=True)
    c1,c2,c3=st.columns([6,1.5,1.7],vertical_alignment='bottom')
    with c1: query=st.text_input('Recherche',placeholder='Ex. : ventilation mécanique en réanimation, paramètres respiratoires...',label_visibility='collapsed')
    with c2: top_k=st.selectbox('Nombre de résultats',[5,10],index=1,label_visibility='collapsed')
    with c3: clicked=st.button('⌕  Rechercher',use_container_width=True)
    st.markdown('<div style="font-size:12px;color:#64748b;margin-top:8px">🔥 Recherches populaires : &nbsp; <span style="background:#edf1ff;border-radius:20px;padding:5px 9px">Ventilation mécanique</span> &nbsp; <span style="background:#edf1ff;border-radius:20px;padding:5px 9px">Insuffisance respiratoire</span> &nbsp; <span style="background:#edf1ff;border-radius:20px;padding:5px 9px">Oxygénation</span> &nbsp; <span style="background:#edf1ff;border-radius:20px;padding:5px 9px">Réanimation</span></div></div>',unsafe_allow_html=True)
    if missing:
        st.warning('Index documentaire absent. Placez les fichiers .txt du corpus dans data/corpus/, puis exécutez pipeline.py.')
        st.caption('Fichiers attendus : '+', '.join(missing))
    else:
        try:
            nd,nt,stats=corpus_stats(); a,b,c,d=st.columns(4)
            with a: stat('📄',f'{nd:,}'.replace(',',' '),'Documents médicaux','#dcecff')
            with b: stat('▤',f'{nt:,}'.replace(',',' '),'Termes indexés','#e8e2ff')
            with c: stat('🚀',str(top_k),'Résultats maximum','#d9f7ed')
            with d: stat('🎯','BM25','Modèle de recherche','#ffeadb')
        except Exception as e: st.info(f'Statistiques indisponibles : {e}')
    if clicked:
        if not query.strip(): st.info('Saisissez quelques mots-clés médicaux pour lancer la recherche.')
        elif engine is None: st.error('Le moteur n’est pas prêt. Vérifiez que l’index a été généré.')
        else:
            with st.spinner('Recherche des documents les plus pertinents...'): results,terms=engine.search(query.strip(),top_k=top_k)
            st.caption('Termes après prétraitement : '+(', '.join(terms) if terms else 'aucun terme reconnu'))
            left,right=st.columns([3.2,1])
            with left: show_results(results,terms)
            with right:
                st.markdown('<div class="side-card"><h4>💡 Conseils</h4><p>✅ Utilisez des mots-clés précis<br>✅ Essayez différents termes<br>✅ Combinez plusieurs mots</p></div><div class="side-card"><h4>📈 À propos</h4><p>MedSearch est un moteur documentaire médical basé sur BM25 et le traitement linguistique du français.</p></div>',unsafe_allow_html=True)
    else:
        st.markdown('<div class="side-card"><b style="color:#18366c">💡 Commencez votre recherche</b><p>Entrez quelques mots-clés médicaux. Les documents les plus pertinents seront classés selon leur score BM25.</p></div>',unsafe_allow_html=True)
elif page.startswith('ⓘ'):
    st.markdown('<div class="section-title">ⓘ &nbsp; À propos de MedSearch</div><div class="hero"><div class="hero-accent"></div><h1>La recherche documentaire médicale, simplifiée.</h1><p>Un mini moteur spécialisé dans l’exploration d’un corpus francophone en réanimation.</p></div>',unsafe_allow_html=True)
    a,b=st.columns(2)
    with a: st.markdown('### 🧠 Traitement linguistique'); st.write('Normalisation, tokenisation, suppression des mots vides et lemmatisation française avec spaCy.')
    with b: st.markdown('### 🎯 Classement BM25'); st.write('Classement selon la fréquence des termes, leur rareté dans le corpus et la longueur des documents.')
    st.info('Outil pédagogique de recherche documentaire : il ne fournit pas de diagnostic et ne remplace pas un avis médical.')
elif page.startswith('▥'):
    st.markdown('<div class="section-title">▥ &nbsp; Statistiques du corpus</div>',unsafe_allow_html=True)
    if missing: st.warning('Les statistiques apparaîtront après la génération de l’index.')
    else:
        nd,nt,s=corpus_stats(); a,b,c=st.columns(3)
        with a: stat('📄',str(nd),'Documents','#dcecff')
        with b: stat('▤',str(nt),'Termes uniques','#e8e2ff')
        with c: stat('📏',f'{s.get("avgdl",0):.1f}','Longueur moyenne (tokens)','#d9f7ed')
else:
    for n,title,desc in [('01','Préparer le corpus','Déposer les fichiers médicaux .txt dans data/corpus/.'),('02','Construire l’index','Exécuter pipeline.py pour générer l’index inversé, le vocabulaire et les statistiques.'),('03','Saisir une requête','Entrer quelques termes médicaux dans la barre de recherche.'),('04','Consulter les résultats','Examiner les documents classés par score BM25 et ouvrir leur contenu.')]:
        st.markdown(f'<div class="result-wrap"><span class="doc-tag">ÉTAPE {n}</span><div class="result-title">{title}</div><div class="excerpt">{desc}</div></div>',unsafe_allow_html=True)
st.markdown('<footer>MedSearch · Mini-projet d’Indexation et de Recherche d’Information · Interface pédagogique</footer>',unsafe_allow_html=True)
