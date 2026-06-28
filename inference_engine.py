from knowledge_base import gejala, kerusakan, rules

def cf_combine(cf1, cf2):
    if cf1 is None:
        return cf2
    if cf2 is None:
        return cf1
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 + (cf1 * cf2)
    else:
        return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


def forward_chaining(selected_gejala, cf_user):
    triggered_rules = []

    for rule in rules:
        antecedents = rule["antecedent"]
        if all(g in selected_gejala for g in antecedents):
            premise_cf = min(cf_user.get(g, 1.0) for g in antecedents)
            conclusion_cf = premise_cf * rule["cf_rule"]
            triggered_rules.append({
                "rule_id": rule["id"],
                "consequent": rule["consequent"],
                "cf": conclusion_cf,
                "deskripsi_rule": rule["deskripsi"],
            })

    hypothesis_cf = {}
    rule_details = {}
    for tr in triggered_rules:
        h = tr["consequent"]
        if h not in hypothesis_cf:
            hypothesis_cf[h] = tr["cf"]
            rule_details[h] = [tr]
        else:
            old_cf = hypothesis_cf[h]
            new_cf = cf_combine(old_cf, tr["cf"])
            hypothesis_cf[h] = new_cf
            rule_details[h].append(tr)

    results = []
    for kode, cf_total in hypothesis_cf.items():
        data = kerusakan[kode]
        cf_percent = round(cf_total * 100, 1)
        results.append({
            "kode": kode,
            "nama": data["nama"],
            "cf": cf_total,
            "cf_percent": cf_percent,
            "deskripsi": data["deskripsi"],
            "saran": data["saran"],
            "rules_terpicu": rule_details.get(kode, []),
        })

    results.sort(key=lambda x: x["cf"], reverse=True)
    return results


def get_all_gejala():
    return [{"id": k, "nama": v} for k, v in gejala.items()]


def get_kerusakan_by_code(kode):
    return kerusakan.get(kode)

def get_rule_count():
    return len(rules)

def get_gejala_count():
    return len(gejala)

def get_kerusakan_count():
    return len(kerusakan)
