import re

RESUMES = [
    {
        "id": "01",
        "candidate": "Arjun Sharma",
        "raw_skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"
    },
    {
        "id": "02",
        "candidate": "Priya Nair",
        "raw_skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"
    },
    {
        "id": "03",
        "candidate": "Rahul Gupta",
        "raw_skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"
    },
    {
        "id": "04",
        "candidate": "Sneha Patel",
        "raw_skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"
    },
    {
        "id": "05",
        "candidate": "Vikram Singh",
        "raw_skills": "C++, Algoritms, Data Structure, competitive programming, python"
    },
    {
        "id": "06",
        "candidate": "Ananya Krishnan",
        "raw_skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"
    },
    {
        "id": "07",
        "candidate": "Karan Mehta",
        "raw_skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"
    },
    {
        "id": "08",
        "candidate": "Deepika Rao",
        "raw_skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"
    },
    {
        "id": "09",
        "candidate": "Aditya Kumar",
        "raw_skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"
    },
    {
        "id": "10",
        "candidate": "Meera Iyer",
        "raw_skills": "python, R, statistics, ML, regression, clustering, Power-BI"
    }
]

JOB_DESCRIPTIONS = [
    {
        "id": "JD-1",
        "company": "Kakao",
        "role": "ML Engineer",
        "skills": [
            "Python", "Machine Learning", "Deep Learning",
            "TensorFlow", "PyTorch", "SQL",
            "Data Visualization", "NLP", "BERT",
            "Feature Engineering", "Statistics"
        ]
    },
    {
        "id": "JD-2",
        "company": "Naver",
        "role": "Backend Engineer",
        "skills": [
            "Java", "Spring Boot", "MySQL",
            "PostgreSQL", "Microservices",
            "Docker", "Kubernetes",
            "REST API", "CI/CD", "Redis"
        ]
    },
    {
        "id": "JD-3",
        "company": "Line",
        "role": "Frontend Engineer",
        "skills": [
            "JavaScript", "React", "Vue",
            "TypeScript", "REST API",
            "HTML/CSS", "Node.js",
            "GraphQL", "Redux", "Jest", "AWS"
        ]
    }
]

SKILL_ALIASES = {
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",

    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",

    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",

    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",

    "feature engineering": "feature_engineering",

    "statistics": "statistics",
    "regression": "regression",
    "clustering": "clustering",

    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",

    "pandas": "pandas",
    "numpy": "numpy",

    "react": "react",
    "reacts": "react",
    "reactjs": "react",

    "vue": "vue",
    "vue.js": "vue",

    "redux": "redux",
    "tailwind": "tailwind",

    "html/css": "html_css",

    "jest": "jest",
    "graphql": "graphql",

    "node.js": "nodejs",
    "nodejs": "nodejs",

    "flask": "flask",

    "spring boot": "spring_boot",
    "springboot": "spring_boot",

    "rest api": "rest_api",
    "rest": "rest_api",

    "microservices": "microservices",

    "sql": "sql",
    "mysql": "mysql",
    "postgresql": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",

    "docker": "docker",

    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",

    "ci/cd": "ci_cd",

    "aws": "aws",

    "android": "android",
    "firebase": "firebase",

    "algorithms": "algorithms",
    "algoritms": "algorithms",

    "data structure": "data_structures",

    "competitive programming": "competitive_programming",

    "ui/ux": "ui_ux",
    "figma": "figma"
}