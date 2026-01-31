def offline_response(prompt, lang="en"):
    offline_knowledge = {
        "en": {
            "project management": "Project management is the process of planning, executing, and controlling tasks.",
            "ai": "Artificial Intelligence simulates human intelligence."
        },
        "ar": {
            "إدارة المشاريع": "إدارة المشاريع هي عملية تخطيط وتنفيذ ومتابعة الأعمال.",
            "الذكاء الاصطناعي": "الذكاء الاصطناعي هو محاكاة الذكاء البشري."
        }
    }

    for key in offline_knowledge.get(lang, {}):
        if key.lower() in prompt.lower():
            return offline_knowledge[lang][key]

    return "⚠ Offline Mode: No predefined answer available."
