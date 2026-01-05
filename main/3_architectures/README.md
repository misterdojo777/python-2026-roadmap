# Layer 3: Architectures

**Build production-grade systems with Python**

You've mastered the language and professional development practices. Now learn to architect and deploy real-world applications — automation scripts and production-ready APIs.

---

## 📚 Structure

### **a_automations/** — Practical Automation Patterns
Build production-quality automation scripts

| Module | Topic | Time | What You'll Build |
|--------|-------|------|-------------------|
| file_management | Cleanup scripts, organization, batch processing | 2-3h | Smart file organizer |
| data_processing | Validation, transformation, ETL pipelines | 3-4h | Data ETL system |
| system_tasks | Scheduling, monitoring, logging patterns | 3-4h | System monitor |

**Automations Total**: ~8-11 hours

---

### **b_production_api/** — Full-Stack Web Development
Build a complete, deployment-ready REST API

| Module | Topic | Time | What You'll Build |
|--------|-------|------|-------------------|
| 01_setup_docker | Docker basics, docker-compose, environments | 2-3h | Containerized dev environment |
| 02_fastapi_core | Routers, dependencies, Pydantic validation | 3-4h | REST API with validation |
| 03_database | SQLAlchemy 2.0 async, sessions, Alembic | 3-4h | Database-backed API |
| 04_advanced_patterns | Middleware, auth, dependency injection | 2-3h | Secure, scalable API |
| 05_testing_deployment | API tests, GitHub Actions CI/CD | 3-4h | Automated test pipeline |
| 06_background_jobs | Celery workers, Redis, scheduled tasks | 3-4h | Async task processing |
| capstone_api | Complete production API project | 4-6h | Full-featured application |

**Production API Total**: ~20-28 hours

---

## 🎯 Learning Outcomes

After completing Architectures, you will be able to:

### Automations
✅ **Build file management scripts** that organize, clean, and process files
✅ **Create ETL pipelines** for data validation and transformation
✅ **Implement system monitoring** with scheduling and logging
✅ **Write reusable automation patterns** applicable to any project

### Production API
✅ **Containerize applications** with Docker and docker-compose
✅ **Build REST APIs** with FastAPI and async patterns
✅ **Work with databases** using SQLAlchemy 2.0 async ORM
✅ **Implement authentication** and authorization
✅ **Set up CI/CD** with GitHub Actions
✅ **Process background jobs** with Celery and Redis
✅ **Deploy production applications** following best practices

---

## 🚀 Prerequisites

### Required Knowledge
Before starting Architectures, you must complete:
- ✅ **Foundation Layer** (Core + Advanced)
- ✅ **Building Programs Layer** (all modules)

### Why Prerequisites Matter
Architectures applies EVERYTHING you've learned:
- **Foundation** provides language mastery
- **Building Programs** teaches quality practices
- **Architectures** combines both in complex systems

### Additional Requirements

**For Automations**:
- Understanding of file systems and paths (Building Programs Module 01)
- Error handling skills (Building Programs Module 02)

**For Production API**:
- Docker installed on your system
- Basic understanding of HTTP and REST concepts
- Familiarity with databases (we'll teach SQLAlchemy, but know what databases are)

---

## 🛤️ Learning Paths

You can choose your path through Architectures:

### Path 1: Automations First (Recommended for Most)
Best if you want immediately practical skills
```
a_automations/file_management
  ↓
a_automations/data_processing
  ↓
a_automations/system_tasks
  ↓
b_production_api/ (full sequence)
```

### Path 2: Jump to Production API
Best if you're specifically aiming for web development
```
b_production_api/ (complete all modules)
  ↓
a_automations/ (if time permits)
```

### Path 3: Parallel Learning
Best if you have time and want comprehensive skills
```
a_automations/file_management
  ↓
b_production_api/01_setup_docker
  ↓
a_automations/data_processing
  ↓
b_production_api/02_fastapi_core
(continue alternating)
```

**Recommendation**: Path 1 (Automations First) — builds confidence with smaller, achievable wins before tackling the complex Production API.

---

## 🧩 Section Breakdown

### a_automations/ — Practical Automation

**What You'll Learn**:
- File system operations at scale
- Data validation and transformation
- ETL (Extract, Transform, Load) patterns
- Scheduling tasks (cron, schedule library)
- System monitoring and logging
- Configuration management

**Real-World Applications**:
- Organize downloads folder by file type
- Validate and transform CSV data
- Monitor log files for errors
- Automated backups and cleanup
- Data migration scripts

**Technologies**: Python standard library, pathlib, schedule, logging, pandas

---

### b_production_api/ — Full-Stack Web Development

**What You'll Learn**:
- Docker and containerization
- FastAPI framework (modern async Python web framework)
- PostgreSQL database with SQLAlchemy 2.0 async
- Database migrations with Alembic
- Authentication and authorization
- Middleware and dependency injection
- API testing (pytest for APIs)
- CI/CD with GitHub Actions
- Background job processing with Celery
- Redis as message broker
- Production deployment patterns

**Real-World Applications**:
- RESTful APIs for web/mobile apps
- Microservices architecture
- Background email/report generation
- Data processing pipelines
- User authentication systems

**Technologies**: FastAPI, PostgreSQL, SQLAlchemy 2.0, Alembic, Docker, Celery, Redis, GitHub Actions

---

## 💡 Learning Strategies

### For Automations

1. **Start small, scale up** — begin with single-file scripts, expand to modules
2. **Test on sample data** — don't practice on real important files!
3. **Add logging everywhere** — understand what your scripts are doing
4. **Schedule and automate** — make scripts run without your intervention

### For Production API

1. **Follow module order strictly** — each builds on the previous
2. **Use Docker from day one** — don't try to install Postgres locally
3. **Read error messages carefully** — Docker/database errors can be verbose
4. **Test constantly** — run pytest after every change
5. **Commit frequently** — this is complex, protect your progress
6. **Use Postman or similar** — test your API endpoints manually

---

## 🎓 Completion Checklist

### Automations
- [ ] **file_management**
  - [ ] Built file organizer script
  - [ ] Implemented batch processing
  - [ ] Added logging and error handling
  - [ ] All tests passing

- [ ] **data_processing**
  - [ ] Created ETL pipeline
  - [ ] Validated and transformed data
  - [ ] Handled edge cases
  - [ ] All tests passing

- [ ] **system_tasks**
  - [ ] Implemented monitoring script
  - [ ] Added scheduling
  - [ ] Configured logging
  - [ ] All tests passing

### Production API
- [ ] **01_setup_docker**
  - [ ] Docker and docker-compose installed
  - [ ] Postgres running in container
  - [ ] Environment variables configured
  - [ ] Connected to database

- [ ] **02_fastapi_core**
  - [ ] Created FastAPI app
  - [ ] Implemented routers
  - [ ] Added Pydantic models
  - [ ] API tests passing

- [ ] **03_database**
  - [ ] SQLAlchemy 2.0 models created
  - [ ] Async sessions configured
  - [ ] Migrations working with Alembic
  - [ ] Database tests passing

- [ ] **04_advanced_patterns**
  - [ ] Middleware implemented
  - [ ] Authentication working
  - [ ] Dependency injection used
  - [ ] All tests passing

- [ ] **05_testing_deployment**
  - [ ] API test suite complete
  - [ ] GitHub Actions workflow created
  - [ ] CI passing on all commits
  - [ ] Deployment documented

- [ ] **06_background_jobs**
  - [ ] Celery worker configured
  - [ ] Redis broker running
  - [ ] Tasks executing successfully
  - [ ] Scheduled tasks working

- [ ] **capstone_api**
  - [ ] All features implemented
  - [ ] Full test coverage
  - [ ] CI/CD pipeline working
  - [ ] Ready for deployment

---

## 🔍 Common Pitfalls & Solutions

### Automations Pitfalls

**Pitfall 1: Not Testing on Sample Data**
- ❌ Testing file deletion scripts on real files
- ✅ Create sample data directory for testing

**Pitfall 2: Hardcoded Paths**
- ❌ `path = "/Users/you/Documents"`
- ✅ Use config files or environment variables

**Pitfall 3: No Logging**
- ❌ Silent failures
- ✅ Log every important operation

### Production API Pitfalls

**Pitfall 1: Not Using Docker**
- ❌ Installing Postgres locally → version conflicts
- ✅ Use docker-compose for all services

**Pitfall 2: Blocking Async Functions**
- ❌ Using sync database calls in async FastAPI
- ✅ Use SQLAlchemy 2.0 async throughout

**Pitfall 3: Skipping Tests**
- ❌ "I'll test it manually in Postman"
- ✅ Write pytest tests for every endpoint

**Pitfall 4: Committing Secrets**
- ❌ Hardcoded passwords in code
- ✅ Use .env files (and .gitignore them!)

---

## 🛠️ Tools & Technologies

### Automations Stack
| Tool | Purpose |
|------|---------|
| pathlib | File system operations |
| schedule | Task scheduling |
| logging | Structured logging |
| pandas | Data transformation (optional) |
| python-dotenv | Environment configuration |

### Production API Stack
| Tool | Purpose |
|------|---------|
| Docker | Containerization |
| PostgreSQL | Database |
| FastAPI | Web framework |
| SQLAlchemy 2.0 | Async ORM |
| Alembic | Database migrations |
| Pydantic | Data validation |
| Celery | Background jobs |
| Redis | Message broker |
| pytest | API testing |
| GitHub Actions | CI/CD |
| httpx | HTTP client (testing) |

---

## 🔗 What's Next?

### After Completing Architectures

**Congratulations!** You've achieved Python mastery. You can now:
- Build professional Python applications
- Create production-ready APIs
- Deploy with Docker and CI/CD
- Process background jobs
- Write clean, tested, type-safe code

**Career Paths You're Ready For**:
- Backend Python Developer
- API Developer
- DevOps Engineer (Python focus)
- Automation Engineer
- Full-Stack Developer (with frontend skills)

**Continue Learning**:
- Add a frontend (React, Vue, or Svelte)
- Learn cloud deployment (AWS, GCP, Azure)
- Explore data engineering (Airflow, Spark)
- Study ML/AI with Python (if interested)
- Contribute to open-source projects

---

## 📝 Tips for Success

### General
1. **Take your time** — Architectures is the most complex layer
2. **Build real projects** — apply what you learn immediately
3. **Read documentation** — FastAPI, SQLAlchemy docs are excellent
4. **Debug systematically** — use logging, not print statements
5. **Ask for help** — Architecture problems can be tricky

### Automations Specific
- Start with simple scripts, add features incrementally
- Test destructive operations (file deletion) carefully
- Log everything for debugging
- Make scripts idempotent (safe to run multiple times)

### Production API Specific
- Learn Docker basics before starting (official Docker tutorial)
- Use database migrations from day one (easier than manual changes)
- Test API endpoints as you build them
- Keep services running in Docker (Postgres, Redis)
- Read FastAPI documentation alongside modules

---

**Ready to build production systems?**

**For Automations**:
```bash
cd 3_architectures/a_automations/file_management
cat README.md
```

**For Production API**:
```bash
cd 3_architectures/b_production_api/01_setup_docker
cat README.md
```

🐍 **Build systems that matter!**
