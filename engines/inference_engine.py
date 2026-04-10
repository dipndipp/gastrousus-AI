"""
inference_engine.py
===================
Mesin inferensi dengan evaluasi probabilitas parsial berbobot rata-rata.

Sistem telah dikalibrasi ulang dari Strict Forward-Chaining menuju
Partial Evaluation (Mirip aplikasi contoh).
  1. Menghitung 'Completion Ratio' tiap intermediate node
  2. Mengakumulasikan dan merata-rata ratio tersebut untuk diagnosis 
     dengan probabilitas (%).
"""

from engines.knowledge_base import INTERMEDIATE_RULES, DISEASE_RULES


def evaluate_intermediate_nodes(active_symptoms: set[int]) -> dict[int, float]:
    """
    Hitung persentase keterpenuhan gejala tiap intermediate node.
    
    Returns:
        dict { node_id: float_percentage (0.0 - 1.0) }
    """
    result = {}
    for node_id, rule in INTERMEDIATE_RULES.items():
        required = set(rule["requires"])
        if not required:
            result[node_id] = 0.0
            continue
            
        matched = required.intersection(active_symptoms)
        ratio = len(matched) / len(required)
        result[node_id] = ratio
        
    return result


def calculate_scores(active_symptoms: set[int]) -> dict[int, dict]:
    """
    Hitung probabilitas penyakit dengan metode Partial Node Evaluation.
    Menghasilkan skor persentil desimal dinamis yang mendekati perhitungan 
    probabilitas aplikasi eksternal (contoh).
    """
    intermediate_status = evaluate_intermediate_nodes(active_symptoms)
    scores = {}

    for disease_id, rule in DISEASE_RULES.items():
        required_nodes = rule["requires"]
        total_nodes = len(required_nodes)
        
        if total_nodes == 0:
            continue

        # Hitung rata-rata keterpenuhan pecahan per-node
        total_ratio = 0.0
        matched_nodes_list = []
        missing_nodes_list = []
        
        for node_id in required_nodes:
            node_name = INTERMEDIATE_RULES[node_id]["name"]
            node_ratio = intermediate_status.get(node_id, 0.0)
            
            total_ratio += node_ratio
            
            if node_ratio >= 1.0:
                matched_nodes_list.append(node_name)
            else:
                missing_nodes_list.append(node_name)

        # Rata-rata didapat dari (Jumlah Pecahan / Total Syarat Node)
        final_score = round((total_ratio / total_nodes) * 100, 2)
        
        # Kalkulasi pure match indikator 
        total_symptoms_req = 0
        matched_symptoms_count = 0
        for node_id in required_nodes:
            req_set = set(INTERMEDIATE_RULES[node_id]["requires"])
            total_symptoms_req += len(req_set)
            matched_symptoms_count += len(req_set.intersection(active_symptoms))

        scores[disease_id] = {
            "name": rule["name"],
            "description": rule.get("description", ""),
            "saran": rule.get("saran", ""),
            "score": final_score,               # ex: 83.33 %
            "matched": matched_symptoms_count,
            "total": total_symptoms_req,
            "matched_nodes": matched_nodes_list,
            "missing_nodes": missing_nodes_list,
        }

    return scores


def get_diagnosis(scores: dict[int, dict], threshold: float) -> list[dict]:
    diagnosed = [
        data for data in scores.values()
        if data["score"] >= threshold
    ]
    return sorted(diagnosed, key=lambda x: x["score"], reverse=True)


def get_active_intermediate_summary(active_symptoms: set[int]) -> list[dict]:
    status = evaluate_intermediate_nodes(active_symptoms)
    summary = []
    for node_id, ratio in status.items():
        is_active = ratio >= 1.0  # Dianggap aktif sepenuhnya jika rasio 100%
        summary.append({
            "id": node_id,
            "name": INTERMEDIATE_RULES[node_id]["name"],
            "ratio": ratio,
            "active": is_active,
            "requires": INTERMEDIATE_RULES[node_id]["requires"],
        })
    return summary