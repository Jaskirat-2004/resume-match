"""
CONFIG FOR RESUME PARSER

ALL_SKILLS    - the whitelist. Matching is now an INTERSECTION with this set, so
                anything that is not a known skill is invisible and no blacklist
                has to grow forever to keep junk out.

TOKEN RULES - important, read before adding anything.
The tokeniser splits on every character that is not a-z, 0-9, + or #. So every
entry in a skill set must be a SINGLE TOKEN made only of those characters.

    "power bi"      will NEVER match      -> put it in SKILL_PHRASES
    "node.js"       will NEVER match      -> put it in SKILL_PHRASES
    "c++"           matches fine
    "postgresql"    matches fine

Multi-word and punctuated skills go in SKILL_PHRASES, which is applied to the
raw text BEFORE splitting and collapses them into one canonical token.

AMBIGUITY RULE - the second thing to check before adding a word.
Matching cannot see context, so a word that is usually plain English in a JD or
a resume produces fake matches and fake "missing" skills. Bare words like these
are NOT skills here, only the phrase that makes them one is:

    "rest"      (the rest of the team)      -> "rest api"         -> restapi
    "solid"     (solid understanding of)    -> "solid principles" -> solidprinciples
    "batch"     (2025 batch passouts)       -> "batch processing" -> batchprocessing
    "cv"        (send your CV)              -> "computer vision"  -> computervision
    "mobile"    (Mobile: 98xxxxxxxx)        -> android, ios, flutter ... instead

Known ambiguous words that are KEPT because they are usually the skill:
excel ("excel in a fast-paced team"), r (R&D is neutralised in SKILL_PHRASES),
spring, express, swift, rust, shell, reporting, pipeline.
"""

# ================================ SKILLS BY DOMAIN ================================
# One domain per set. To add a skill, find the right domain and add a single token.
# To add a whole new domain, define the set and add it to SKILLS_BY_DOMAIN below.

PROGRAMMING_LANGUAGES = {
    "python","java","javascript","typescript","c++","c#","golang","rust",
    "ruby","php","scala","kotlin","swift","perl","matlab","dart","elixir",
    "haskell","clojure","lua","groovy","assembly","fortran","cobol","vba",
    "bash","shell","powershell","sql","r","dotnet",
    # "c" is deliberately left out: too ambiguous as a bare token.
    # "go" is deliberately left out: go-live, go-to. Write "golang".
}

WEB_FRONTEND = {
    "html","html5","css","css3","sass","scss","tailwind","bootstrap",
    "react","angular","vue","svelte","nextjs",
    "nuxt","jquery","redux","webpack","vite","babel","eslint","storybook",
    "responsivedesign","accessibility","wcag","dom","spa","pwa","figma","webgl",
    "ajax","jsx","rxjs","htmx","threejs","materialui",
}

WEB_BACKEND = {
    "fastapi","django","flask","express","nodejs","nestjs","spring",
    "springboot","laravel","rails","aspnet","gin","fiber","tornado","pyramid",
    "graphql","restapi","api","grpc","soap","websocket","websockets",
    "oauth","jwt","microservices","monolith","mvc","orm","sqlalchemy","hibernate",
    "celery","rabbitmq","kafka","redis","nginx","apache","gunicorn","uvicorn",
    "pydantic","jinja","jinja2","swagger","openapi","postman",
    "json","xml","yaml","regex","webhooks","socketio","prisma","sequelize",
    "mongoose","memcached",
}

DATABASES = {
    "postgresql","mysql","mariadb","sqlite","oracle",
    "sqlserver","mongodb","cassandra","dynamodb","couchdb","neo4j","redis",
    "elasticsearch","opensearch","solr","clickhouse","snowflake","bigquery",
    "redshift","databricks","duckdb","influxdb","timescaledb","cockroachdb",
    "firestore","supabase","nosql","tsql","plsql",
    "indexing","normalization","denormalization","sharding","replication",
    "acid","olap","oltp","storedprocedures","cte","joins","partitioning",
    "queryoptimization","performancetuning","erd",
}

DATA_ENGINEERING = {
    "etl","elt","airflow","dagster","prefect","luigi","nifi","dbt","spark",
    "pyspark","hadoop","hive","presto","trino","flink","beam","kafka",
    "kinesis","glue","emr","datalake","datawarehouse","lakehouse",
    "pipeline","ingestion","batchprocessing","streaming","cdc","upsert",
    "idempotent","backfill","watermark","parquet","avro","orc",
    "deltalake","iceberg","hudi","dataflow","orchestration","scheduler","dag",
    "pandas","polars","numpy","dask",
    "informatica","talend","ssis","fivetran","airbyte","debezium",
    "azuredatafactory","synapse","msfabric","dataproc","pubsub",
    "datamodeling","dimensionalmodeling","starschema","snowflakeschema","scd",
    "facttables","datamart","dataquality","greatexpectations","datagovernance",
}

DATA_ANALYTICS_BI = {
    "tableau","powerbi","looker","lookml","lookerstudio","superset","metabase",
    "qlik","quicksight","ssrs","ssas","dax","powerquery",
    "excel","googlesheets","pivot","vlookup","dashboard",
    "reporting","mis","visualization","kpi",
    "metrics","analytics","segmentation","cohort","funnel","forecasting",
    "statistics","statistical","regression","correlation","hypothesis",
    "abtesting","matplotlib","seaborn","plotly","d3","ggplot",
    "eda","datacleaning","sas","spss","stata","alteryx","knime",
    "jupyter","streamlit","scipy","statsmodels",
}

MACHINE_LEARNING = {
    "ai","machinelearning","deeplearning","nlp","llm","computervision",
    "tensorflow","keras","pytorch","sklearn","xgboost","lightgbm",
    "catboost","huggingface","transformers","spacy","nltk","opencv",
    "classification","clustering","regression","embeddings","embedding",
    "finetuning","rag","inference","supervisedlearning","unsupervised","neuralnetworks","reinforcementlearning",
    "cnn","rnn","lstm","transformer",
    "bert","gpt","mlops","mlflow","kubeflow","sagemaker","vertexai","langchain",
    "vectordb","pinecone","chromadb","faiss","featureengineering",
    "genai","promptengineering","langgraph","llamaindex","ollama","openai",
    "qdrant","weaviate","milvus","onnx","yolo","timeseries","anomalydetection",
}

DEVOPS_CLOUD = {
    "aws","azure","gcp","cloud","docker","dockercompose","kubernetes","helm",
    "terraform","ansible","puppet","chef","vagrant","jenkins","gitlab","githubactions",
    "circleci","travis","argocd","cicd","devops","sre","podman","openshift",
    "orchestration","serverless","lambda","ec2","s3","rds","vpc","iam",
    "cloudformation","cloudwatch","eks","ecs","fargate","route53",
    "athena","sqs","sns","gcs","bigtable",
    "vercel","netlify","heroku","cloudflare",
    "prometheus","grafana","datadog","splunk","elk","logging","monitoring",
    "observability","alerting","autoscaling","loadbalancer","nginx",
    "linux","unix","networking","dns","ssl","tls",
}

MOBILE = {
    "android","ios","flutter","reactnative","swiftui","xamarin","ionic",
    "cordova","kotlin","swift","objectivec","gradle","xcode","playstore",
    "appstore",
}

TESTING_QA = {
    "testing","qa","pytest","unittest","junit","testng","jest","mocha","chai",
    "cypress","selenium","playwright","appium","cucumber","robotframework",
    "tdd","bdd","unittesting","integrationtesting","regressiontesting","smoketesting",
    "e2e","codecoverage","mocking","fixtures","loadtesting","jmeter","locust","postman",
}

SECURITY = {
    "security","cybersecurity","encryption","hashing","authentication",
    "authorization","oauth","saml","sso","jwt","owasp","penetration",
    "vulnerability","firewall","siem","compliance","gdpr",
    "hipaa","soc2","pci","cryptography","ssl","tls","xss","csrf","sqlinjection",
}

TOOLS_PRACTICES = {
    "git","github","gitlab","bitbucket","svn","jira","confluence","trello",
    "asana","notion","slack","agile","scrum","kanban","sprint","standup",
    "retrospective","codereview","pairprogramming","documentation","uml",
    "designpatterns","solidprinciples","refactoring","debugging","profiling",
    "versioncontrol","branching","rebase","pullrequest",
    "msoffice","sharepoint",
}

DOMAIN_BUSINESS = {
    "stakeholder","requirementsgathering","roadmap","backlog",
    "prioritization","estimation","budgeting","forecasting","procurement",
    "crm","erp","salesforce","sap","automation",
    "sla",
}


SKILLS_BY_DOMAIN = {
    "Programming Languages": PROGRAMMING_LANGUAGES,
    "Web Frontend":          WEB_FRONTEND,
    "Web Backend":           WEB_BACKEND,
    "Databases":             DATABASES,
    "Data Engineering":      DATA_ENGINEERING,
    "Data Analytics & BI":   DATA_ANALYTICS_BI,
    "Machine Learning & AI": MACHINE_LEARNING,
    "DevOps & Cloud":        DEVOPS_CLOUD,
    "Mobile":                MOBILE,
    "Testing & QA":          TESTING_QA,
    "Security":              SECURITY,
    "Tools & Practices":     TOOLS_PRACTICES,
    "Business & Domain":     DOMAIN_BUSINESS,
}

# The flat vocabulary the analyzer matches against.
ALL_SKILLS = frozenset().union(*SKILLS_BY_DOMAIN.values())


# ================================ SKILL PHRASES ================================
# Multi-word or punctuated skills. Applied to the LOWERCASED text BEFORE splitting,
# so each phrase collapses into one canonical token that survives the tokeniser.
# Longest phrases are applied first, so "amazon web services" wins over "amazon".
#
# Two things to know:
# 1. str.replace() is a SUBSTRING replace, not a whole-word one. "data lake" also
#    fires inside "data lakes", leaving "datalakes", which is not a skill. So every
#    common plural gets its own entry below. ("sql server" is NOT here yet for the
#    same reason: it would fire inside "mysql server" and eat mysql.)
# 2. A value may hold TWO tokens separated by a space, e.g. "docker dockercompose".
#    The phrase is replaced before splitting, so both survive: a resume saying
#    "Docker Compose" still matches a JD that only says "Docker".

SKILL_PHRASES = {
    # ---- machine learning & ai ----
    "machine learning":            "machinelearning",
    "deep learning":               "deeplearning",
    "natural language processing": "nlp",
    "computer vision":             "computervision",
    "large language model":        "llm",
    "large language models":       "llm",
    "feature engineering":         "featureengineering",
    "scikit-learn":                "sklearn",
    "scikit learn":                "sklearn",
    "hugging face":                "huggingface",
    "neural network":              "neuralnetworks",
    "neural networks":             "neuralnetworks",
    "reinforcement learning":      "reinforcementlearning",
    "supervised learning":         "supervisedlearning",
    "generative ai":               "genai",
    "gen ai":                      "genai",
    "prompt engineering":          "promptengineering",
    "vector database":             "vectordb",
    "vector databases":            "vectordb",
    "vector db":                   "vectordb",
    "llama index":                 "llamaindex",
    "time series":                 "timeseries",
    "time-series":                 "timeseries",
    "anomaly detection":           "anomalydetection",
    "vertex ai":                   "vertexai",

    # ---- web ----
    "node.js":                     "nodejs",
    "next.js":                     "nextjs",
    "nest.js":                     "nestjs",
    "vue.js":                      "vue",
    "express.js":                  "express",
    "react.js":                    "react",
    "react native":                "reactnative",
    "d3.js":                       "d3",
    "three.js":                    "threejs",
    "socket.io":                   "socketio",
    "material ui":                 "materialui",
    "material-ui":                 "materialui",
    ".net":                        "dotnet",
    "asp.net":                     "aspnet",
    "objective-c":                 "objectivec",
    "spring boot":                 "spring springboot",
    "rest api":                    "restapi",
    "rest apis":                   "restapi",
    "restful api":                 "restapi",
    "restful apis":                "restapi",
    "responsive design":           "responsivedesign",

    # ---- databases ----
    "stored procedures":           "storedprocedures",
    "microsoft sql server":        "sqlserver",
    "ms sql server":               "sqlserver",
    "t-sql":                       "tsql",
    "pl/sql":                      "plsql",
    "no-sql":                      "nosql",
    "query optimization":          "queryoptimization",
    "query optimisation":          "queryoptimization",
    "performance tuning":          "performancetuning",

    # ---- data engineering ----
    "data lake":                   "datalake",
    "data lakes":                  "datalake",
    "data lakehouse":              "lakehouse",
    "data warehouse":              "datawarehouse",
    "data warehouses":             "datawarehouse",
    "data warehousing":            "datawarehouse",
    "delta lake":                  "deltalake",
    "change data capture":         "cdc",
    "batch processing":            "batchprocessing",
    "azure data factory":          "azure azuredatafactory",
    "azure synapse":               "azure synapse",
    "microsoft fabric":            "msfabric",
    "pub/sub":                     "pubsub",
    "data modeling":               "datamodeling",
    "data modelling":              "datamodeling",
    "dimensional modeling":        "dimensionalmodeling",
    "dimensional modelling":       "dimensionalmodeling",
    "star schema":                 "starschema",
    "snowflake schema":            "snowflakeschema",
    "slowly changing dimension":   "scd",
    "slowly changing dimensions":  "scd",
    "fact table":                  "facttables",
    "fact tables":                 "facttables",
    "data mart":                   "datamart",
    "data marts":                  "datamart",
    "data quality":                "dataquality",
    "great expectations":          "greatexpectations",
    "data governance":             "datagovernance",

    # ---- analytics & bi ----
    "power bi":                    "powerbi",
    "power query":                 "powerquery",
    "looker studio":               "lookerstudio",
    "google data studio":          "lookerstudio",
    "data studio":                 "lookerstudio",
    "google sheets":               "googlesheets",
    "ms excel":                    "excel",
    "microsoft excel":             "excel",
    "ms office":                   "msoffice",
    "microsoft office":            "msoffice",
    "a/b testing":                 "abtesting",
    "exploratory data analysis":   "eda",
    "data cleaning":               "datacleaning",
    "data cleansing":              "datacleaning",

    # ---- devops & cloud ----
    "ci/cd":                       "cicd",
    "amazon web services":         "aws",
    "google cloud platform":       "gcp",
    "google cloud":                "gcp",
    "microsoft azure":             "azure",
    "github actions":              "githubactions",
    "docker compose":              "docker dockercompose",
    "docker-compose":              "docker dockercompose",

    # ---- testing ----
    "unit testing":                "unittesting",
    "unit tests":                  "unittesting",
    "integration testing":         "integrationtesting",
    "regression testing":          "regressiontesting",
    "smoke testing":               "smoketesting",
    "load testing":                "loadtesting",
    "code coverage":               "codecoverage",
    "robot framework":             "robotframework",
    "end-to-end":                  "e2e",

    # ---- security ----
    "sql injection":               "sqlinjection",
    "single sign-on":              "sso",
    "single sign on":              "sso",

    # ---- tools & practices ----
    "version control":             "versioncontrol",
    "pull request":                "pullrequest",
    "pull requests":               "pullrequest",
    "code review":                 "codereview",
    "code reviews":                "codereview",
    "pair programming":            "pairprogramming",
    "design patterns":             "designpatterns",
    "solid principles":            "solidprinciples",
    "requirements gathering":      "requirementsgathering",

    # ---- neutralisers: map to a NON-skill token on purpose ----
    # The intersect then drops them, so the skill hidden inside never fires.
    "r&d":                         "randd",
}


# ================================ SKILL ALIASES ================================
# Different spellings of the SAME skill, collapsed to one canonical token.
# Applied AFTER tokenising and BEFORE the intersect. Every value here must itself
# be in ALL_SKILLS, or the alias silently deletes the skill.

SKILL_ALIASES = {
    "slas": "sla",
    "postgres":       "postgresql",
    "psql":           "postgresql",
    "k8s":            "kubernetes",
    "js":             "javascript",
    "ts":             "typescript",
    "py":             "python",
    "torch":          "pytorch",
    "ml":             "machinelearning",
    "dl":             "deeplearning",
    "visualisation":  "visualization",
    "normalisation":  "normalization",
    "mssql":          "sqlserver",
    "reactjs":        "react",
    "vuejs":          "vue",
    "angularjs":      "angular",
    "expressjs":      "express",
    "apis":           "api",
    "dags":           "dag",
    "kpis":           "kpi",
    "llms":           "llm",
    "restful":        "restapi",
    "dashboards":     "dashboard",
    "pipelines":      "pipeline",
    "containers":     "docker",
    "spreadsheets":   "excel",
    "stakeholders":   "stakeholder",
    "adf":            "azuredatafactory",
    "mui":            "materialui",
}


# ================================ DISPLAY NAMES ================================
# Canonical token -> how it should be shown to a human. Anything not listed here
# is displayed with .title() or .upper() as the template prefers.

DISPLAY_NAMES = {
    "powerbi":            "Power BI",
    "machinelearning":    "Machine Learning",
    "deeplearning":       "Deep Learning",
    "nodejs":             "Node.js",
    "nextjs":             "Next.js",
    "reactnative":        "React Native",
    "dotnet":             ".NET",
    "aspnet":             "ASP.NET",
    "springboot":         "Spring Boot",
    "cicd":               "CI/CD",
    "githubactions":      "GitHub Actions",
    "abtesting":          "A/B Testing",
    "sklearn":            "scikit-learn",
    "datalake":           "Data Lake",
    "datawarehouse":      "Data Warehouse",
    "featureengineering": "Feature Engineering",
    "objectivec":         "Objective-C",
    "sqlinjection":       "SQL Injection",
    "vertexai":           "Vertex AI",
    "e2e":                "End-to-End",
    "nlp":                "NLP",
    "sql":                "SQL",
    "aws":                "AWS",
    "gcp":                "GCP",
    "api":                "API",
    "restapi":            "REST API",
    "etl":                "ETL",
    "elt":                "ELT",
    "kpi":                "KPI",
    "ai":                 "AI",
    "computervision":     "Computer Vision",
    "llm":                "LLM",
    "css":                "CSS",
    "html":               "HTML",
    "qa":                 "QA",
    "tdd":                "TDD",
    "bdd":                "BDD",
    "orm":                "ORM",
    "jwt":                "JWT",
    "dag":                "DAG",
    "cdc":                "CDC",
    "sso":                "SSO",
    "golang":             "Go",
    "nosql":              "NoSQL",
    "tsql":               "T-SQL",
    "plsql":              "PL/SQL",
    "sqlserver":          "SQL Server",
    "dax":                "DAX",
    "powerquery":         "Power Query",
    "ssis":               "SSIS",
    "ssrs":               "SSRS",
    "ssas":               "SSAS",
    "sas":                "SAS",
    "spss":               "SPSS",
    "mis":                "MIS",
    "eda":                "EDA",
    "lookml":             "LookML",
    "lookerstudio":       "Looker Studio",
    "googlesheets":       "Google Sheets",
    "msoffice":           "MS Office",
    "azuredatafactory":   "Azure Data Factory",
    "msfabric":           "Microsoft Fabric",
    "pubsub":             "Pub/Sub",
    "deltalake":          "Delta Lake",
    "datamodeling":       "Data Modeling",
    "dimensionalmodeling":"Dimensional Modeling",
    "starschema":         "Star Schema",
    "snowflakeschema":    "Snowflake Schema",
    "scd":                "Slowly Changing Dimensions",
    "facttables":         "Fact Tables",
    "datamart":           "Data Mart",
    "dataquality":        "Data Quality",
    "datacleaning":       "Data Cleaning",
    "datagovernance":     "Data Governance",
    "greatexpectations":  "Great Expectations",
    "batchprocessing":    "Batch Processing",
    "queryoptimization":  "Query Optimization",
    "performancetuning":  "Performance Tuning",
    "genai":              "Generative AI",
    "promptengineering":  "Prompt Engineering",
    "vectordb":           "Vector Database",
    "llamaindex":         "LlamaIndex",
    "openai":             "OpenAI",
    "neuralnetworks":     "Neural Networks",
    "reinforcementlearning": "Reinforcement Learning",
    "supervisedlearning": "Supervised Learning",
    "timeseries":         "Time Series",
    "anomalydetection":   "Anomaly Detection",
    "onnx":               "ONNX",
    "yolo":               "YOLO",
    "dockercompose":      "Docker Compose",
    "json":               "JSON",
    "xml":                "XML",
    "yaml":               "YAML",
    "ajax":               "AJAX",
    "jsx":                "JSX",
    "rxjs":               "RxJS",
    "htmx":               "htmx",
    "threejs":            "Three.js",
    "materialui":         "Material UI",
    "socketio":           "Socket.IO",
    "responsivedesign":   "Responsive Design",
    "solidprinciples":    "SOLID Principles",
    "requirementsgathering": "Requirements Gathering",
    "unittesting":        "Unit Testing",
    "integrationtesting": "Integration Testing",
    "regressiontesting":  "Regression Testing",
    "smoketesting":       "Smoke Testing",
    "codecoverage":       "Code Coverage",
    "robotframework":     "Robot Framework",
    "pullrequest":        "Pull Requests",
    "codereview":         "Code Review",
    "postgresql":         "PostgreSQL",
    "mysql":              "MySQL",
    "sqlite":             "SQLite",
    "mongodb":            "MongoDB",
    "clickhouse":         "ClickHouse",
    "bigquery":           "BigQuery",
    "dynamodb":           "DynamoDB",
    "duckdb":             "DuckDB",
    "dbt":                "dbt",
    "numpy":              "NumPy",
    "pandas":             "pandas",
    "pyspark":            "PySpark",
    "fastapi":            "FastAPI",
    "javascript":         "JavaScript",
    "typescript":         "TypeScript",
    "github":             "GitHub",
    "gitlab":             "GitLab",
    "pytorch":            "PyTorch",
    "tensorflow":         "TensorFlow",
    "xgboost":            "XGBoost",
    "opencv":             "OpenCV",
    "langchain":          "LangChain",
    "huggingface":        "Hugging Face",
    "graphql":            "GraphQL",
    "sqlalchemy":         "SQLAlchemy",
    "php":                "PHP",
    "vba":                "VBA",
    "ios":                "iOS",
    "linux":              "Linux",
    "devops":             "DevOps",
    "mlops":              "MLOps",
    "kubernetes":         "Kubernetes",
    "gcs":                "GCS",
    "sqs":                "SQS",
    "sns":                "SNS",
    # added 27-Dec, found via the skills page
    "acid": "ACID",
    "bert": "BERT",
    "cnn": "CNN",
    "cockroachdb": "CockroachDB",
    "couchdb": "CouchDB",
    "crm": "CRM",
    "csrf": "CSRF",
    "css3": "CSS3",
    "cte": "CTE",
    "designpatterns": "Design Patterns",
    "dns": "DNS",
    "dom": "DOM",
    "ec2": "EC2",
    "ecs": "ECS",
    "eks": "EKS",
    "elk": "ELK",
    "emr": "EMR",
    "erd": "ERD",
    "erp": "ERP",
    "gdpr": "GDPR",
    "gpt": "GPT",
    "grpc": "gRPC",
    "hipaa": "HIPAA",
    "html5": "HTML5",
    "iam": "IAM",
    "influxdb": "InfluxDB",
    "loadbalancer": "Load Balancer",
    "loadtesting": "Load Testing",
    "lstm": "LSTM",
    "mariadb": "MariaDB",
    "matlab": "MATLAB",
    "mvc": "MVC",
    "nestjs": "NestJS",
    "neo4j": "Neo4j",
    "nltk": "NLTK",
    "oauth": "OAuth",
    "olap": "OLAP",
    "oltp": "OLTP",
    "openapi": "OpenAPI",
    "opensearch": "OpenSearch",
    "openshift": "OpenShift",
    "orc": "ORC",
    "owasp": "OWASP",
    "pairprogramming": "Pair Programming",
    "pci": "PCI DSS",
    "pwa": "PWA",
    "rabbitmq": "RabbitMQ",
    "rag": "RAG",
    "rds": "RDS",
    "rnn": "RNN",
    "route53": "Route 53",
    "s3": "S3",
    "saml": "SAML",
    "sap": "SAP",
    "scss": "SCSS",
    "siem": "SIEM",
    "sla": "SLA",
    "soap": "SOAP",
    "soc2": "SOC 2",
    "spa": "SPA",
    "sre": "SRE",
    "ssl": "SSL",
    "storedprocedures": "Stored Procedures",
    "svn": "SVN",
    "swiftui": "SwiftUI",
    "timescaledb": "TimescaleDB",
    "tls": "TLS",
    "uml": "UML",
    "versioncontrol": "Version Control",
    "vlookup": "VLOOKUP",
    "vpc": "VPC",
    "wcag": "WCAG",
    "webgl": "WebGL",
    "websocket": "WebSocket",
    "websockets": "WebSockets",
    "xss": "XSS",
    "sagemaker": "SageMaker",
    "quicksight": "QuickSight",
    "cloudformation": "CloudFormation",
    "cloudwatch": "CloudWatch",
    "circleci": "CircleCI",
    "argocd": "Argo CD",
    "chromadb": "ChromaDB",
    "lightgbm": "LightGBM",
    "catboost": "CatBoost",
    "mlflow": "MLflow",
    "finetuning": "Fine-tuning",
    "powershell": "PowerShell",
    "jquery": "jQuery",
    "sharepoint": "SharePoint",
    "spacy": "spaCy",
    "scipy": "SciPy",
    "jmeter": "JMeter",
    "testng": "TestNG",
    "junit": "JUnit",
    "playstore": "Play Store",
    "appstore": "App Store",
    "nifi": "NiFi",
    "langgraph": "LangGraph",
    "faiss": "FAISS",
    "eslint": "ESLint",
    "d3": "D3.js",
    "ggplot": "ggplot2",
    "bigtable": "Bigtable",
}


# ================================ ROLE PROFILES ================================
# A job role -> the domains it draws on. This powers the "what does this system
# know about for role X" page. Add a role by naming the domains it uses.

ROLE_PROFILES = {
    "Software Engineer": [
        "Programming Languages","Web Backend","Databases","Testing & QA",
        "Tools & Practices","DevOps & Cloud",
    ],
    "Backend Developer": [
        "Programming Languages","Web Backend","Databases","Testing & QA",
        "Tools & Practices",
    ],
    "Frontend Developer": [
        "Programming Languages","Web Frontend","Testing & QA","Tools & Practices",
    ],
    "Full Stack Developer": [
        "Programming Languages","Web Frontend","Web Backend","Databases",
        "Testing & QA","Tools & Practices",
    ],
    "Data Engineer": [
        "Programming Languages","Data Engineering","Databases","DevOps & Cloud",
        "Tools & Practices",
    ],
    "Data Analyst": [
        "Data Analytics & BI","Databases","Programming Languages",
        "Business & Domain",
    ],
    "Data Scientist": [
        "Programming Languages","Machine Learning & AI","Data Analytics & BI",
        "Databases",
    ],
    "ML Engineer": [
        "Programming Languages","Machine Learning & AI","DevOps & Cloud",
        "Data Engineering",
    ],
    "DevOps Engineer": [
        "DevOps & Cloud","Programming Languages","Tools & Practices","Security",
    ],
    "Cloud Engineer": [
        "DevOps & Cloud","Security","Programming Languages","Tools & Practices",
    ],
    "Mobile Developer": [
        "Mobile","Programming Languages","Testing & QA","Tools & Practices",
    ],
    "QA Engineer": [
        "Testing & QA","Programming Languages","Tools & Practices",
    ],
    "Security Engineer": [
        "Security","DevOps & Cloud","Programming Languages","Tools & Practices",
    ],
    "Database Administrator": [
        "Databases","DevOps & Cloud","Programming Languages",
    ],
    "Business Analyst": [
        "Business & Domain","Data Analytics & BI","Databases",
    ],
}

# ================================ HELPERS ================================

def skills_for_role(role: str) -> set:
    """Every skill this system knows about for a given role. Empty set if unknown."""
    skills = set()
    for domain in ROLE_PROFILES.get(role, []):
        skills |= SKILLS_BY_DOMAIN.get(domain, set())
    return skills


def display(token: str) -> str:
    """Human-readable form of a canonical skill token."""
    return DISPLAY_NAMES.get(token, token.title())
