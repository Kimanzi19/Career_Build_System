import sqlite3
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
from collections import Counter

SKILL_SYNONYMS = {
    'sick': ['patient', 'medical', 'healthcare', 'health', 'clinical', 'hospital', 'nursing', 'care'],
    'helping sick': ['patient care', 'healthcare', 'medical', 'nursing', 'doctor', 'hospital', 'clinical'],
    'help people': ['social work', 'counseling', 'therapy', 'care', 'support', 'humanitarian', 'nursing', 'medicine'],
    'doctor': ['physician', 'medical doctor', 'medicine', 'diagnosis', 'surgery', 'clinical', 'healthcare'],
    'nurse': ['nursing', 'patient care', 'healthcare', 'hospital', 'medical'],
    'medical': ['healthcare', 'clinical', 'hospital', 'patient', 'medicine', 'doctor', 'nursing'],
    'health': ['healthcare', 'medical', 'wellness', 'fitness', 'nutrition', 'therapy', 'clinical'],
    'coding': ['programming', 'software', 'development', 'python', 'javascript', 'web', 'engineering'],
    'computers': ['it', 'software', 'hardware', 'technical', 'programming', 'systems', 'technology'],
    'websites': ['web development', 'frontend', 'backend', 'html', 'css', 'javascript', 'react', 'web'],
    'apps': ['mobile', 'android', 'ios', 'flutter', 'react native', 'software', 'application'],
    'data': ['analytics', 'statistics', 'sql', 'python', 'excel', 'visualization', 'science'],
    'hacking': ['cybersecurity', 'security', 'ethical hacking', 'penetration testing', 'network security'],
    'robots': ['robotics', 'automation', 'mechatronics', 'engineering', 'ai', 'machine learning'],
    'money': ['finance', 'accounting', 'banking', 'investment', 'economics', 'financial'],
    'drawing': ['art', 'design', 'creative', 'illustration', 'graphics', 'photoshop', 'artistic'],
    'talking': ['communication', 'sales', 'marketing', 'public relations', 'presenting', 'speaking'],
    'teaching': ['education', 'training', 'instruction', 'coaching', 'mentoring', 'teacher'],
    'writing': ['content', 'copywriting', 'technical writing', 'journalism', 'editing', 'author'],
    'building': ['construction', 'engineering', 'architecture', 'civil', 'design', 'structural'],
    'machines': ['mechanical', 'engineering', 'manufacturing', 'automation', 'industrial'],
    'electricity': ['electrical', 'electronics', 'power', 'engineering', 'circuits', 'energy'],
    'cars': ['automotive', 'mechanical', 'engineering', 'vehicles', 'transportation', 'motor'],
    'plants': ['agriculture', 'farming', 'botany', 'horticulture', 'crops', 'forestry', 'gardening', 'flora', 'vegetation'],
    'environment': ['environmental', 'conservation', 'ecology', 'nature', 'sustainability', 'green', 'climate', 'earth', 'ecosystem'],
    'nature': ['environmental', 'conservation', 'ecology', 'outdoor', 'forestry', 'agriculture', 'wildlife', 'natural'],
    'outdoors': ['field work', 'agriculture', 'forestry', 'wildlife', 'environmental', 'surveying', 'conservation', 'nature'],
    'animals': ['veterinary', 'zoology', 'wildlife', 'conservation', 'pets', 'livestock', 'fauna', 'biology'],
    'trees': ['forestry', 'arboriculture', 'conservation', 'environmental', 'forest', 'woodland', 'silviculture'],
    'forest': ['forestry', 'conservation', 'environmental', 'ecology', 'trees', 'wildlife', 'nature'],
    'green': ['environmental', 'sustainability', 'conservation', 'eco-friendly', 'renewable', 'nature'],
    'earth': ['environmental', 'geology', 'conservation', 'geography', 'climate', 'nature', 'planet'],
    'sustainability': ['environmental', 'conservation', 'green', 'renewable', 'eco-friendly', 'climate', 'environment'],
    'conservation': ['environmental', 'wildlife', 'nature', 'protection', 'preservation', 'ecology', 'sustainability'],
    'farming': ['agriculture', 'agronomy', 'crops', 'livestock', 'farm management', 'cultivation'],
    'crops': ['agriculture', 'agronomy', 'farming', 'crop science', 'botany', 'cultivation', 'harvest'],
    'soil': ['agriculture', 'geology', 'environmental', 'earth science', 'farming', 'agronomy'],
    'garden': ['horticulture', 'agriculture', 'botany', 'landscaping', 'plants', 'cultivation'],
    'math': ['mathematics', 'statistics', 'analytics', 'calculus', 'algebra', 'engineering', 'quantitative'],
    'science': ['biology', 'chemistry', 'physics', 'research', 'laboratory', 'stem', 'scientific'],
    'organizing': ['management', 'administration', 'planning', 'coordination', 'logistics', 'organization'],
    'helping': ['care', 'support', 'service', 'assistance', 'aid', 'humanitarian', 'social work'],
    'creating': ['creative', 'design', 'art', 'innovation', 'making', 'building', 'production'],
    'fixing': ['repair', 'maintenance', 'technical', 'troubleshooting', 'engineering', 'mechanic'],
    'analyzing': ['analysis', 'research', 'data', 'investigation', 'evaluation', 'assessment'],
}

CAREER_KEYWORDS = {
    'forestry officer': ['forest', 'trees', 'conservation', 'environment', 'nature', 'outdoor', 'wildlife', 'plants', 'ecology', 'sustainability'],
    'agricultural officer': ['agriculture', 'farming', 'crops', 'plants', 'soil', 'farm', 'rural', 'outdoor', 'cultivation'],
    'crop scientist': ['crops', 'plants', 'agriculture', 'farming', 'botany', 'seeds', 'harvest', 'cultivation', 'agronomy'],
    'agronomist': ['soil', 'crops', 'plants', 'agriculture', 'farming', 'field', 'outdoor', 'cultivation', 'agronomy'],
    'environmental scientist': ['environment', 'conservation', 'nature', 'earth', 'climate', 'pollution', 'green', 'sustainability', 'ecology'],
    'conservationist': ['conservation', 'wildlife', 'nature', 'environment', 'protection', 'animals', 'plants', 'ecosystem', 'preservation'],
    'wildlife officer': ['animals', 'wildlife', 'nature', 'conservation', 'forest', 'outdoor', 'protection', 'park', 'game'],
    'veterinary doctor': ['animals', 'pets', 'veterinary', 'vet', 'livestock', 'health', 'medical', 'care', 'surgery'],
    'soil scientist': ['soil', 'earth', 'agriculture', 'geology', 'plants', 'farming', 'environment', 'chemistry'],
    'beekeeper': ['bees', 'honey', 'agriculture', 'nature', 'outdoor', 'animals', 'insects', 'farming'],
    'farm manager': ['farm', 'agriculture', 'crops', 'animals', 'management', 'rural', 'outdoor', 'production'],
    'fisheries officer': ['fish', 'water', 'marine', 'aquaculture', 'ocean', 'lake', 'conservation', 'animals', 'environment'],
    'medical doctor': ['doctor', 'medicine', 'medical', 'health', 'patient', 'hospital', 'clinical', 'healthcare', 'surgery'],
    'nurse': ['nursing', 'care', 'patient', 'hospital', 'medical', 'health', 'helping', 'compassion'],
    'software developer': ['coding', 'programming', 'software', 'developer', 'computer', 'technology', 'app', 'web'],
    'data analyst': ['data', 'analysis', 'statistics', 'excel', 'sql', 'python', 'numbers', 'research'],
    'graphic designer': ['design', 'art', 'creative', 'photoshop', 'illustrator', 'drawing', 'visual', 'artistic'],
    'teacher': ['education', 'teaching', 'school', 'student', 'learning', 'instruction', 'classroom', 'knowledge'],
    'civil engineer': ['engineering', 'construction', 'building', 'infrastructure', 'design', 'structure', 'roads', 'bridges'],
}

def expand_query_with_synonyms(user_input):
    user_input_lower = user_input.lower()
    expanded_terms = set([user_input_lower])
    
    for phrase, synonyms in SKILL_SYNONYMS.items():
        if phrase in user_input_lower:
            expanded_terms.update(synonyms)
    
    words = re.findall(r'\b\w+\b', user_input_lower)
    for word in words:
        if word in SKILL_SYNONYMS:
            expanded_terms.update(SKILL_SYNONYMS[word])
    
    return " ".join(expanded_terms)

def calculate_keyword_match_score(user_input, career_text, career_title):
    user_input_lower = user_input.lower()
    career_text_lower = career_text.lower()
    career_title_lower = career_title.lower()
    
    expanded_terms = expand_query_with_synonyms(user_input)
    expanded_words = set(re.findall(r'\b\w+\b', expanded_terms))
    
    career_words = set(re.findall(r'\b\w+\b', career_text_lower))
    
    matches = 0
    total_weight = 0
    
    title_words = set(re.findall(r'\b\w+\b', career_title_lower))
    user_words = set(re.findall(r'\b\w+\b', user_input_lower))
    
    title_overlap = user_words & title_words
    if title_overlap:
        matches += len(title_overlap) * 3
    
    for word in expanded_words:
        if len(word) < 3:
            continue
        total_weight += 1
        
        if word in career_text_lower:
            matches += 1
            if word in career_title_lower:
                matches += 2
            if career_title_lower in CAREER_KEYWORDS and word in CAREER_KEYWORDS[career_title_lower]:
                matches += 2
    
    if total_weight == 0:
        return 0
    
    raw_score = matches / (total_weight * 0.5)
    return min(raw_score, 1.0)

def get_recommendations(user_skills, min_score=0.01):
    conn = sqlite3.connect('career_system.db')
    
    query = '''
        SELECT c.title, c.description, c.required_skills, r.url 
        FROM careers c 
        LEFT JOIN resources r ON c.id = r.career_id
    '''
    df = pd.read_sql_query(query, conn)
    conn.close()

    if df.empty:
        return []

    scores = []
    
    for idx, row in df.iterrows():
        career_text = f"{row['title']} {row['description']} {row['required_skills']}"
        keyword_score = calculate_keyword_match_score(user_skills, career_text, row['title'])
        
        scores.append({
            'keyword_score': keyword_score,
            'index': idx
        })
    
    expanded_skills = expand_query_with_synonyms(user_skills)
    df['combined_text'] = df['title'] + " " + df['description'] + " " + df['required_skills']
    all_texts = df['combined_text'].tolist() + [expanded_skills]
    
    try:
        vectorizer = TfidfVectorizer(
            stop_words='english',
            ngram_range=(1, 2),
            min_df=1,
            max_features=1000
        )
        tfidf_matrix = vectorizer.fit_transform(all_texts)
        user_vector = tfidf_matrix[-1]
        cosine_sim = cosine_similarity(user_vector, tfidf_matrix[:-1])
        
        for i, sim in enumerate(cosine_sim[0]):
            scores[i]['tfidf_score'] = sim
    except:
        for i in range(len(scores)):
            scores[i]['tfidf_score'] = 0
    
    final_scores = []
    for score_data in scores:
        keyword = score_data['keyword_score']
        tfidf = score_data['tfidf_score']
        idx = score_data['index']
        
        combined = (keyword * 0.7) + (tfidf * 0.3)
        
        if combined > 0.1:
            boosted = combined * 1.5 + 0.2
            boosted = min(boosted, 0.98)
        else:
            boosted = combined
        
        final_scores.append({
            'index': idx,
            'score': boosted,
            'raw_keyword': keyword,
            'raw_tfidf': tfidf
        })
    
    final_scores.sort(key=lambda x: x['score'], reverse=True)
    
    results = []
    for score_data in final_scores[:3]:
        idx = score_data['index']
        row = df.iloc[idx]
        
        display_score = max(score_data['score'], 0.15)
        
        results.append({
            'title': row['title'],
            'description': row['description'],
            'score': round(display_score, 2),
            'url': row['url']
        })
    
    return results

if __name__ == "__main__":
    test_cases = [
        "i love plants and the environment",
        "i love helping sick people",
        "i want to be a doctor",
        "i enjoy coding and building websites",
        "i like working with animals",
        "i love being outdoors with plants",
        "i'm good at math and organizing things",
        "i love trees and forests",
        "i want to help protect nature"
    ]
    
    for test in test_cases:
        print(f"\n{'='*60}")
        print(f"Input: '{test}'")
        results = get_recommendations(test)
        for r in results:
            print(f"  → {r['title']}: {r['score']*100:.0f}%")