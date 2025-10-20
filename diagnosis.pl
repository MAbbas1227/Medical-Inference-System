% ---------- Symptoms for each disease ----------
symptom(chronic_sinusitis, [nasal_congestion, facial_pain, loss_of_smell, nasal_blockage]).
symptom(acute_sinusitis, [fever, headache, nasal_discharge, facial_pressure]).
symptom(post_nasal_drip, [sore_throat, cough, mucus_in_throat, bad_breath]).
symptom(rhinitis, [sneezing, runny_nose, itchy_eyes, watery_eyes]).
symptom(deviated_septum, [breathing_difficulty, nasal_blockage, snoring, facial_pain]).

% ---------- Diagnosis Rules ----------
% Main diagnosis: find the disease with maximum symptom matches
diagnose(Patient, BestDisease, Severity) :-
    findall(Disease-Count,
            (symptom(Disease, SymList),
             findall(S, has(Patient, S), PatientSymptoms),
             intersection(PatientSymptoms, SymList, Matches),
             length(Matches, Count),
             Count > 0),
            Results),
    sort(2, @>=, Results, [BestDisease-Count|_]),   % Pick best match
    classify_severity(Count, Severity).

% ---------- Severity Classification ----------
classify_severity(0, none).
classify_severity(1, mild).
classify_severity(2, moderate).
classify_severity(3, severe).
classify_severity(4, very_severe).

% ---------- Treatments ----------
treatment(chronic_sinusitis, mild, "Steam inhalation, nasal spray").
treatment(chronic_sinusitis, moderate, "Nasal corticosteroids, consult ENT").
treatment(chronic_sinusitis, severe, "Antibiotics + Surgery if required").

treatment(acute_sinusitis, mild, "Rest, hydration, paracetamol").
treatment(acute_sinusitis, moderate, "Nasal spray, consult doctor").
treatment(acute_sinusitis, severe, "Antibiotics, strong medication").

treatment(post_nasal_drip, mild, "Warm fluids, avoid irritants").
treatment(post_nasal_drip, moderate, "Antihistamines, nasal spray").
treatment(post_nasal_drip, severe, "Medical evaluation for allergies").

treatment(rhinitis, mild, "Avoid allergens, saline spray").
treatment(rhinitis, moderate, "Antihistamines").
treatment(rhinitis, severe, "Allergy shots (immunotherapy)").

treatment(deviated_septum, mild, "Breathing exercises, nasal spray").
treatment(deviated_septum, moderate, "ENT consultation").
treatment(deviated_septum, severe, "Surgery (Septoplasty)").

% ---------- Prevention Tips ----------
prevention(chronic_sinusitis, "Avoid smoke, manage allergies, use humidifier").
prevention(acute_sinusitis, "Wash hands, stay hydrated, treat colds early").
prevention(post_nasal_drip, "Avoid dust, drink water, treat allergies").
prevention(rhinitis, "Stay away from pollen/dust, keep house clean").
prevention(deviated_septum, "No direct prevention, surgery if severe").
