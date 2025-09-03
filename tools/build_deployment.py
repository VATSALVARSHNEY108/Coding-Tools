import streamlit as st
import json
import yaml
from utils.helpers import download_button


def render_tools():
    st.header("🚀 Build & Deployment Tools")

    tool_tabs = st.tabs([
        "Dockerfile Generator", "Docker Compose Generator", "CI/CD Pipeline Generator",
        "Package.json Creator", "Requirements.txt Generator", "Environment Config"
    ])

    with tool_tabs[0]:
        dockerfile_generator()

    with tool_tabs[1]:
        docker_compose_generator()

    with tool_tabs[2]:
        cicd_pipeline_generator()

    with tool_tabs[3]:
        package_json_creator()

    with tool_tabs[4]:
        requirements_generator()

    with tool_tabs[5]:
        environment_config()


def dockerfile_generator():
    st.subheader("Dockerfile Generator")

    col1, col2 = st.columns(2)

    with col1:
        base_image = st.selectbox(
            "Base Image:",
            ["node:18-alpine", "python:3.11-slim", "openjdk:17-jdk-slim", "nginx:alpine", "ubuntu:22.04"]
        )

        app_type = st.selectbox(
            "Application Type:",
            ["Node.js", "Python", "Java", "Static Website", "Custom"]
        )

        working_dir = st.text_input("Working Directory:", "/app")

        expose_port = st.number_input("Expose Port:", min_value=1, max_value=65535, value=3000)

    with col2:
        install_deps = st.checkbox("Install Dependencies", value=True)

        if install_deps:
            deps_file = st.text_input("Dependencies File:",
                                      "package.json" if app_type == "Node.js" else "requirements.txt")

        copy_files = st.text_area("Files to Copy (one per line):", ".")

        run_commands = st.text_area(
            "Additional RUN commands:",
            placeholder="RUN apt-get update && apt-get install -y curl"
        )

        start_command = st.text_input("Start Command:", "npm start" if app_type == "Node.js" else "python app.py")

    if st.button("Generate Dockerfile"):
        dockerfile = generate_dockerfile(
            base_image, app_type, working_dir, expose_port,
            install_deps, deps_file if install_deps else None,
            copy_files, run_commands, start_command
        )

        st.subheader("Generated Dockerfile:")
        st.code(dockerfile, language="dockerfile")
        download_button(dockerfile, "Dockerfile")


def generate_dockerfile(base_image, app_type, working_dir, expose_port, install_deps, deps_file, copy_files,
                        run_commands, start_command):
    dockerfile = f"""# Generated Dockerfile for {app_type} application
FROM {base_image}

# Set working directory
WORKDIR {working_dir}

"""

    if app_type == "Node.js":
        dockerfile += """# Install Node.js dependencies
COPY package*.json ./
RUN npm ci --only=production

"""
    elif app_type == "Python":
        dockerfile += """# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

"""
    elif app_type == "Java":
        dockerfile += """# Copy Maven/Gradle files
COPY pom.xml .
# Add Maven dependency installation here if needed

"""

    if run_commands:
        for cmd in run_commands.split('\n'):
            if cmd.strip():
                dockerfile += f"{cmd.strip()}\n"
        dockerfile += "\n"

    # Copy application files
    copy_file_list = [f.strip() for f in copy_files.split('\n') if f.strip()]
    for file_path in copy_file_list:
        dockerfile += f"COPY {file_path} .\n"

    dockerfile += f"\n# Expose port\nEXPOSE {expose_port}\n\n"

    # Add health check
    dockerfile += """# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \\
  CMD curl -f http://localhost:{port}/health || exit 1

""".format(port=expose_port)

    dockerfile += f"# Start the application\nCMD [\"{start_command}\"]\n"

    return dockerfile


def docker_compose_generator():
    st.subheader("Docker Compose Generator")

    services = []

    # Service configuration
    num_services = st.number_input("Number of Services:", min_value=1, max_value=10, value=2)

    for i in range(num_services):
        st.subheader(f"Service {i + 1}")

        col1, col2 = st.columns(2)

        with col1:
            service_name = st.text_input(f"Service Name:", f"service{i + 1}", key=f"service_name_{i}")
            image = st.text_input(f"Image:", f"myapp:{i + 1}", key=f"image_{i}")
            ports = st.text_input(f"Ports (host:container):", f"{8000 + i}:{3000 + i}", key=f"ports_{i}")

        with col2:
            environment = st.text_area(f"Environment Variables:", "NODE_ENV=production", key=f"env_{i}")
            volumes = st.text_area(f"Volumes:", "./data:/app/data", key=f"volumes_{i}")
            depends_on = st.text_input(f"Depends On:", key=f"depends_{i}")

        services.append({
            'name': service_name,
            'image': image,
            'ports': ports,
            'environment': environment,
            'volumes': volumes,
            'depends_on': depends_on
        })

    # Network configuration
    st.subheader("Network Configuration")
    create_network = st.checkbox("Create custom network")
    network_name = st.text_input("Network Name:", "app-network") if create_network else None

    if st.button("Generate Docker Compose"):
        compose_yaml = generate_docker_compose(services, network_name)

        st.subheader("Generated docker-compose.yml:")
        st.code(compose_yaml, language="yaml")
        download_button(compose_yaml, "docker-compose.yml")


def generate_docker_compose(services, network_name):
    compose = {
        'version': '3.8',
        'services': {}
    }

    for service in services:
        service_config = {
            'image': service['image']
        }

        if service['ports']:
            service_config['ports'] = [service['ports']]

        if service['environment']:
            env_vars = [env.strip() for env in service['environment'].split('\n') if env.strip()]
            service_config['environment'] = env_vars

        if service['volumes']:
            volumes = [vol.strip() for vol in service['volumes'].split('\n') if vol.strip()]
            service_config['volumes'] = volumes

        if service['depends_on']:
            deps = [dep.strip() for dep in service['depends_on'].split(',') if dep.strip()]
            service_config['depends_on'] = deps

        if network_name:
            service_config['networks'] = [network_name]

        compose['services'][service['name']] = service_config

    if network_name:
        compose['networks'] = {
            network_name: {
                'driver': 'bridge'
            }
        }

    return yaml.dump(compose, default_flow_style=False, sort_keys=False)


def cicd_pipeline_generator():
    st.subheader("CI/CD Pipeline Generator")

    platform = st.selectbox("CI/CD Platform:", ["GitHub Actions", "GitLab CI", "Jenkins", "Azure DevOps"])

    if platform == "GitHub Actions":
        github_actions_generator()
    elif platform == "GitLab CI":
        gitlab_ci_generator()
    elif platform == "Jenkins":
        jenkins_generator()
    elif platform == "Azure DevOps":
        azure_devops_generator()


def github_actions_generator():
    st.subheader("GitHub Actions Workflow")

    col1, col2 = st.columns(2)

    with col1:
        workflow_name = st.text_input("Workflow Name:", "CI/CD Pipeline")
        trigger_events = st.multiselect("Trigger Events:", ["push", "pull_request", "schedule"],
                                        ["push", "pull_request"])
        branches = st.text_input("Branches:", "main, develop")

    with col2:
        language = st.selectbox("Language/Runtime:", ["Node.js", "Python", "Java", "Go", "Docker"])
        test_command = st.text_input("Test Command:", "npm test")
        build_command = st.text_input("Build Command:", "npm run build")

    deploy_to = st.selectbox("Deploy to:", ["None", "Heroku", "AWS", "Vercel", "Netlify"])

    if st.button("Generate GitHub Actions Workflow"):
        workflow = generate_github_actions(workflow_name, trigger_events, branches, language, test_command,
                                           build_command, deploy_to)

        st.subheader("Generated .github/workflows/ci.yml:")
        st.code(workflow, language="yaml")
        download_button(workflow, "ci.yml")


def generate_github_actions(workflow_name, trigger_events, branches, language, test_command, build_command, deploy_to):
    branch_list = [branch.strip() for branch in branches.split(',')]

    workflow = f"""name: {workflow_name}

on:
"""

    for event in trigger_events:
        if event in ["push", "pull_request"]:
            workflow += f"""  {event}:
    branches: {branch_list}
"""
        elif event == "schedule":
            workflow += """  schedule:
    - cron: '0 0 * * 0'  # Weekly on Sunday
"""

    workflow += """
jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

"""

    if language == "Node.js":
        workflow += """    - name: Setup Node.js
      uses: actions/setup-node@v3
      with:
        node-version: '18'
        cache: 'npm'

    - name: Install dependencies
      run: npm ci

"""
    elif language == "Python":
        workflow += """    - name: Setup Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt

"""

    workflow += f"""    - name: Run tests
      run: {test_command}

    - name: Build
      run: {build_command}
"""

    if deploy_to != "None":
        workflow += f"""
  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'

    steps:
    - uses: actions/checkout@v3

    - name: Deploy to {deploy_to}
      # Add deployment steps here
      run: echo "Deploying to {deploy_to}"
"""

    return workflow


def gitlab_ci_generator():
    st.subheader("GitLab CI Configuration")

    language = st.selectbox("Language:", ["Node.js", "Python", "Java", "Docker"], key="gitlab_lang")
    stages = st.multiselect("Pipeline Stages:", ["build", "test", "deploy"], ["build", "test"])

    if st.button("Generate GitLab CI"):
        gitlab_ci = f"""# GitLab CI/CD Pipeline
stages:
{chr(10).join(f'  - {stage}' for stage in stages)}

variables:
  NODE_VERSION: "18"
  PYTHON_VERSION: "3.11"

"""

        if "build" in stages:
            if language == "Node.js":
                gitlab_ci += """build:
  stage: build
  image: node:$NODE_VERSION
  script:
    - npm ci
    - npm run build
  artifacts:
    paths:
      - dist/
    expire_in: 1 hour

"""
            elif language == "Python":
                gitlab_ci += """build:
  stage: build
  image: python:$PYTHON_VERSION
  script:
    - pip install -r requirements.txt
    - python setup.py build

"""

        if "test" in stages:
            gitlab_ci += f"""test:
  stage: test
  image: {'node:$NODE_VERSION' if language == 'Node.js' else 'python:$PYTHON_VERSION'}
  script:
    - {'npm ci && npm test' if language == 'Node.js' else 'pip install -r requirements.txt && python -m pytest'}

"""

        if "deploy" in stages:
            gitlab_ci += """deploy:
  stage: deploy
  script:
    - echo "Deploying application"
  only:
    - main

"""

        st.code(gitlab_ci, language="yaml")
        download_button(gitlab_ci, ".gitlab-ci.yml")


def jenkins_generator():
    st.subheader("Jenkinsfile Generator")

    pipeline_type = st.radio("Pipeline Type:", ["Declarative", "Scripted"])

    if pipeline_type == "Declarative":
        jenkinsfile = """pipeline {
    agent any

    environment {
        NODE_VERSION = '18'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'npm ci'
            }
        }

        stage('Test') {
            steps {
                sh 'npm test'
            }
            post {
                always {
                    publishTestResults testResultsPattern: 'test-results.xml'
                }
            }
        }

        stage('Build') {
            steps {
                sh 'npm run build'
            }
        }

        stage('Deploy') {
            when {
                branch 'main'
            }
            steps {
                sh 'echo "Deploying to production"'
            }
        }
    }

    post {
        always {
            cleanWs()
        }
        failure {
            emailext (
                subject: "Build Failed: ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: "Build failed. Check console output at ${env.BUILD_URL}",
                to: "team@example.com"
            )
        }
    }
}
"""
    else:
        jenkinsfile = """node {
    try {
        stage('Checkout') {
            checkout scm
        }

        stage('Install Dependencies') {
            sh 'npm ci'
        }

        stage('Test') {
            sh 'npm test'
        }

        stage('Build') {
            sh 'npm run build'
        }

        if (env.BRANCH_NAME == 'main') {
            stage('Deploy') {
                sh 'echo "Deploying to production"'
            }
        }
    } catch (Exception e) {
        currentBuild.result = 'FAILURE'
        throw e
    } finally {
        cleanWs()
    }
}
"""

    st.code(jenkinsfile, language="groovy")
    download_button(jenkinsfile, "Jenkinsfile")


def azure_devops_generator():
    st.subheader("Azure DevOps Pipeline")

    azure_pipeline = """# Azure DevOps Pipeline
trigger:
- main
- develop

pool:
  vmImage: 'ubuntu-latest'

variables:
  buildConfiguration: 'Release'
  nodeVersion: '18.x'

stages:
- stage: Build
  displayName: 'Build and Test'
  jobs:
  - job: BuildAndTest
    displayName: 'Build and Test Job'
    steps:
    - task: NodeTool@0
      inputs:
        versionSpec: $(nodeVersion)
      displayName: 'Install Node.js'

    - script: |
        npm ci
        npm run build
        npm test
      displayName: 'npm install, build and test'

    - task: PublishTestResults@2
      condition: succeededOrFailed()
      inputs:
        testRunner: JUnit
        testResultsFiles: '**/test-results.xml'

- stage: Deploy
  displayName: 'Deploy to Production'
  condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/main'))
  jobs:
  - deployment: DeployWeb
    displayName: 'Deploy Web App'
    environment: 'production'
    strategy:
      runOnce:
        deploy:
          steps:
          - script: echo "Deploying to production"
            displayName: 'Deploy Application'
"""

    st.code(azure_pipeline, language="yaml")
    download_button(azure_pipeline, "azure-pipelines.yml")


def package_json_creator():
    st.subheader("Package.json Creator")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Package Name:", "my-app")
        version = st.text_input("Version:", "1.0.0")
        description = st.text_area("Description:", "My awesome application")
        author = st.text_input("Author:", "Your Name")
        license = st.selectbox("License:", ["MIT", "Apache-2.0", "GPL-3.0", "BSD-3-Clause"])

    with col2:
        main_file = st.text_input("Main File:", "index.js")
        repository = st.text_input("Repository URL:")
        keywords = st.text_input("Keywords (comma-separated):", "javascript, node, web")
        private = st.checkbox("Private Package")

    st.subheader("Scripts")
    scripts = {}

    script_cols = st.columns(2)
    with script_cols[0]:
        scripts['start'] = st.text_input("Start Script:", "node index.js")
        scripts['test'] = st.text_input("Test Script:", "jest")
        scripts['build'] = st.text_input("Build Script:", "webpack --mode production")

    with script_cols[1]:
        scripts['dev'] = st.text_input("Dev Script:", "nodemon index.js")
        scripts['lint'] = st.text_input("Lint Script:", "eslint .")
        custom_script = st.text_input("Custom Script (name:command):")

    if custom_script and ':' in custom_script:
        name_cmd = custom_script.split(':', 1)
        scripts[name_cmd[0].strip()] = name_cmd[1].strip()

    st.subheader("Dependencies")
    dependencies = st.text_area("Dependencies (package@version, one per line):", "express@^4.18.0\nlodash@^4.17.0")
    dev_dependencies = st.text_area("Dev Dependencies (package@version, one per line):", "nodemon@^2.0.0\njest@^29.0.0")

    if st.button("Generate package.json"):
        package_json = generate_package_json(
            name, version, description, author, license, main_file,
            repository, keywords, private, scripts, dependencies, dev_dependencies
        )

        st.subheader("Generated package.json:")
        st.code(package_json, language="json")
        download_button(package_json, "package.json")


def generate_package_json(name, version, description, author, license, main_file, repository, keywords, private,
                          scripts, dependencies, dev_dependencies):
    package = {
        "name": name,
        "version": version,
        "description": description,
        "main": main_file,
        "scripts": {k: v for k, v in scripts.items() if v},
        "keywords": [kw.strip() for kw in keywords.split(',') if kw.strip()],
        "author": author,
        "license": license
    }

    if private:
        package["private"] = True

    if repository:
        package["repository"] = {
            "type": "git",
            "url": repository
        }

    if dependencies:
        deps = {}
        for dep in dependencies.split('\n'):
            if '@' in dep and dep.strip():
                pkg_version = dep.strip().split('@')
                if len(pkg_version) == 2:
                    deps[pkg_version[0]] = pkg_version[1]
        if deps:
            package["dependencies"] = deps

    if dev_dependencies:
        dev_deps = {}
        for dep in dev_dependencies.split('\n'):
            if '@' in dep and dep.strip():
                pkg_version = dep.strip().split('@')
                if len(pkg_version) == 2:
                    dev_deps[pkg_version[0]] = pkg_version[1]
        if dev_deps:
            package["devDependencies"] = dev_deps

    return json.dumps(package, indent=2)


def requirements_generator():
    st.subheader("Requirements.txt Generator")

    st.info("This tool helps you create a requirements.txt file for Python projects")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Common Packages")
        common_packages = {
            "Flask": "flask",
            "Django": "django",
            "FastAPI": "fastapi",
            "Requests": "requests",
            "NumPy": "numpy",
            "Pandas": "pandas",
            "Matplotlib": "matplotlib",
            "Scikit-learn": "scikit-learn",
            "SQLAlchemy": "sqlalchemy",
            "Pytest": "pytest"
        }

        selected_packages = []
        for pkg_name, pkg_id in common_packages.items():
            if st.checkbox(pkg_name, key=f"pkg_{pkg_id}"):
                version = st.text_input(f"{pkg_name} version:", "latest", key=f"ver_{pkg_id}")
                selected_packages.append((pkg_id, version))

    with col2:
        st.subheader("Custom Packages")
        custom_packages = st.text_area(
            "Additional packages (one per line):",
            placeholder="package-name==1.0.0\nanother-package>=2.0.0",
            height=200
        )

        include_dev = st.checkbox("Include development dependencies")
        if include_dev:
            dev_packages = st.text_area(
                "Development packages:",
                placeholder="pytest==7.0.0\nblack==22.0.0",
                height=100
            )

    if st.button("Generate requirements.txt"):
        requirements = []

        # Add selected common packages
        for pkg_id, version in selected_packages:
            if version == "latest":
                requirements.append(pkg_id)
            else:
                requirements.append(f"{pkg_id}=={version}")

        # Add custom packages
        if custom_packages:
            for pkg in custom_packages.split('\n'):
                if pkg.strip():
                    requirements.append(pkg.strip())

        requirements_content = '\n'.join(requirements)

        if include_dev and dev_packages:
            requirements_content += "\n\n# Development dependencies\n"
            for pkg in dev_packages.split('\n'):
                if pkg.strip():
                    requirements_content += pkg.strip() + '\n'

        st.subheader("Generated requirements.txt:")
        st.code(requirements_content)
        download_button(requirements_content, "requirements.txt")


def environment_config():
    st.subheader("Environment Configuration Generator")

    config_type = st.selectbox("Configuration Type:", [".env", "config.json", "config.yaml"])

    st.subheader("Environment Variables")

    # Common environment categories
    categories = ["Database", "API Keys", "Application", "Security", "External Services"]

    all_vars = {}

    for category in categories:
        with st.expander(f"{category} Configuration"):
            if category == "Database":
                db_type = st.selectbox("Database Type:", ["PostgreSQL", "MySQL", "MongoDB", "Redis"], key="db_type")
                host = st.text_input("Database Host:", "localhost", key="db_host")
                port = st.number_input("Database Port:", value=5432 if db_type == "PostgreSQL" else 3306, key="db_port")
                name = st.text_input("Database Name:", "myapp", key="db_name")
                user = st.text_input("Database User:", "admin", key="db_user")
                password = st.text_input("Database Password:", "password", type="password", key="db_pass")

                all_vars.update({
                    "DB_TYPE": db_type.lower(),
                    "DB_HOST": host,
                    "DB_PORT": str(port),
                    "DB_NAME": name,
                    "DB_USER": user,
                    "DB_PASSWORD": password
                })

            elif category == "API Keys":
                jwt_secret = st.text_input("JWT Secret:", "your-secret-key", key="jwt_secret")
                api_key = st.text_input("External API Key:", "your-api-key", key="api_key")

                all_vars.update({
                    "JWT_SECRET": jwt_secret,
                    "API_KEY": api_key
                })

            elif category == "Application":
                app_name = st.text_input("Application Name:", "MyApp", key="app_name")
                environment = st.selectbox("Environment:", ["development", "staging", "production"], key="app_env")
                port = st.number_input("Application Port:", value=3000, key="app_port")
                debug = st.selectbox("Debug Mode:", ["true", "false"], key="app_debug")

                all_vars.update({
                    "APP_NAME": app_name,
                    "NODE_ENV": environment,
                    "PORT": str(port),
                    "DEBUG": debug
                })

    # Custom variables
    st.subheader("Custom Variables")
    custom_vars = st.text_area(
        "Additional variables (KEY=value, one per line):",
        placeholder="CUSTOM_SETTING=value\nANOTHER_VAR=123"
    )

    if custom_vars:
        for line in custom_vars.split('\n'):
            if '=' in line and line.strip():
                key, value = line.split('=', 1)
                all_vars[key.strip()] = value.strip()

    if st.button("Generate Configuration"):
        if config_type == ".env":
            config_content = generate_env_file(all_vars)
        elif config_type == "config.json":
            config_content = generate_json_config(all_vars)
        elif config_type == "config.yaml":
            config_content = generate_yaml_config(all_vars)

        st.subheader(f"Generated {config_type}:")
        st.code(config_content, language="bash" if config_type == ".env" else config_type.split('.')[1])
        download_button(config_content, config_type)


def generate_env_file(variables):
    content = "# Environment Configuration\n"
    content += "# Generated automatically\n\n"

    # Group variables by category
    categories = {
        "Application Settings": ["APP_NAME", "NODE_ENV", "PORT", "DEBUG"],
        "Database Configuration": ["DB_TYPE", "DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"],
        "Security": ["JWT_SECRET", "API_KEY"]
    }

    for category, keys in categories.items():
        found_vars = {k: v for k, v in variables.items() if k in keys}
        if found_vars:
            content += f"# {category}\n"
            for key, value in found_vars.items():
                content += f"{key}={value}\n"
            content += "\n"

    # Add remaining variables
    remaining = {k: v for k, v in variables.items() if not any(k in cat_keys for cat_keys in categories.values())}
    if remaining:
        content += "# Other Configuration\n"
        for key, value in remaining.items():
            content += f"{key}={value}\n"

    return content


def generate_json_config(variables):
    config = {}

    # Organize into nested structure
    for key, value in variables.items():
        if key.startswith("DB_"):
            if "database" not in config:
                config["database"] = {}
            config["database"][key.lower().replace("db_", "")] = value
        elif key.startswith("APP_"):
            if "application" not in config:
                config["application"] = {}
            config["application"][key.lower().replace("app_", "")] = value
        else:
            config[key.lower()] = value

    return json.dumps(config, indent=2)


def generate_yaml_config(variables):
    config = {}

    # Organize into nested structure
    for key, value in variables.items():
        if key.startswith("DB_"):
            if "database" not in config:
                config["database"] = {}
            config["database"][key.lower().replace("db_", "")] = value
        elif key.startswith("APP_"):
            if "application" not in config:
                config["application"] = {}
            config["application"][key.lower().replace("app_", "")] = value
        else:
            config[key.lower()] = value

    return yaml.dump(config, default_flow_style=False)


import streamlit as st
import json
import yaml
from utils.helpers import download_button


def render_tools():
    st.header("🚀 Build & Deployment Tools")

    tool_tabs = st.tabs([
        "Dockerfile Generator", "Docker Compose Generator", "CI/CD Pipeline Generator",
        "Package.json Creator", "Requirements.txt Generator", "Environment Config"
    ])

    with tool_tabs[0]:
        dockerfile_generator()

    with tool_tabs[1]:
        docker_compose_generator()

    with tool_tabs[2]:
        cicd_pipeline_generator()

    with tool_tabs[3]:
        package_json_creator()

    with tool_tabs[4]:
        requirements_generator()

    with tool_tabs[5]:
        environment_config()


def dockerfile_generator():
    st.subheader("Dockerfile Generator")

    col1, col2 = st.columns(2)

    with col1:
        base_image = st.selectbox(
            "Base Image:",
            ["node:18-alpine", "python:3.11-slim", "openjdk:17-jdk-slim", "nginx:alpine", "ubuntu:22.04"]
        )

        app_type = st.selectbox(
            "Application Type:",
            ["Node.js", "Python", "Java", "Static Website", "Custom"]
        )

        working_dir = st.text_input("Working Directory:", "/app")

        expose_port = st.number_input("Expose Port:", min_value=1, max_value=65535, value=3000)

    with col2:
        install_deps = st.checkbox("Install Dependencies", value=True)

        if install_deps:
            deps_file = st.text_input("Dependencies File:",
                                      "package.json" if app_type == "Node.js" else "requirements.txt")

        copy_files = st.text_area("Files to Copy (one per line):", ".")

        run_commands = st.text_area(
            "Additional RUN commands:",
            placeholder="RUN apt-get update && apt-get install -y curl"
        )

        start_command = st.text_input("Start Command:", "npm start" if app_type == "Node.js" else "python app.py")

    if st.button("Generate Dockerfile"):
        dockerfile = generate_dockerfile(
            base_image, app_type, working_dir, expose_port,
            install_deps, deps_file if install_deps else None,
            copy_files, run_commands, start_command
        )

        st.subheader("Generated Dockerfile:")
        st.code(dockerfile, language="dockerfile")
        download_button(dockerfile, "Dockerfile")


def generate_dockerfile(base_image, app_type, working_dir, expose_port, install_deps, deps_file, copy_files,
                        run_commands, start_command):
    dockerfile = f"""# Generated Dockerfile for {app_type} application
FROM {base_image}

# Set working directory
WORKDIR {working_dir}

"""

    if app_type == "Node.js":
        dockerfile += """# Install Node.js dependencies
COPY package*.json ./
RUN npm ci --only=production

"""
    elif app_type == "Python":
        dockerfile += """# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

"""
    elif app_type == "Java":
        dockerfile += """# Copy Maven/Gradle files
COPY pom.xml .
# Add Maven dependency installation here if needed

"""

    if run_commands:
        for cmd in run_commands.split('\n'):
            if cmd.strip():
                dockerfile += f"{cmd.strip()}\n"
        dockerfile += "\n"

    # Copy application files
    copy_file_list = [f.strip() for f in copy_files.split('\n') if f.strip()]
    for file_path in copy_file_list:
        dockerfile += f"COPY {file_path} .\n"

    dockerfile += f"\n# Expose port\nEXPOSE {expose_port}\n\n"

    # Add health check
    dockerfile += """# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \\
  CMD curl -f http://localhost:{port}/health || exit 1

""".format(port=expose_port)

    dockerfile += f"# Start the application\nCMD [\"{start_command}\"]\n"

    return dockerfile


def docker_compose_generator():
    st.subheader("Docker Compose Generator")

    services = []

    # Service configuration
    num_services = st.number_input("Number of Services:", min_value=1, max_value=10, value=2)

    for i in range(num_services):
        st.subheader(f"Service {i + 1}")

        col1, col2 = st.columns(2)

        with col1:
            service_name = st.text_input(f"Service Name:", f"service{i + 1}", key=f"service_name_{i}")
            image = st.text_input(f"Image:", f"myapp:{i + 1}", key=f"image_{i}")
            ports = st.text_input(f"Ports (host:container):", f"{8000 + i}:{3000 + i}", key=f"ports_{i}")

        with col2:
            environment = st.text_area(f"Environment Variables:", "NODE_ENV=production", key=f"env_{i}")
            volumes = st.text_area(f"Volumes:", "./data:/app/data", key=f"volumes_{i}")
            depends_on = st.text_input(f"Depends On:", key=f"depends_{i}")

        services.append({
            'name': service_name,
            'image': image,
            'ports': ports,
            'environment': environment,
            'volumes': volumes,
            'depends_on': depends_on
        })

    # Network configuration
    st.subheader("Network Configuration")
    create_network = st.checkbox("Create custom network")
    network_name = st.text_input("Network Name:", "app-network") if create_network else None

    if st.button("Generate Docker Compose"):
        compose_yaml = generate_docker_compose(services, network_name)

        st.subheader("Generated docker-compose.yml:")
        st.code(compose_yaml, language="yaml")
        download_button(compose_yaml, "docker-compose.yml")


def generate_docker_compose(services, network_name):
    compose = {
        'version': '3.8',
        'services': {}
    }

    for service in services:
        service_config = {
            'image': service['image']
        }

        if service['ports']:
            service_config['ports'] = [service['ports']]

        if service['environment']:
            env_vars = [env.strip() for env in service['environment'].split('\n') if env.strip()]
            service_config['environment'] = env_vars

        if service['volumes']:
            volumes = [vol.strip() for vol in service['volumes'].split('\n') if vol.strip()]
            service_config['volumes'] = volumes

        if service['depends_on']:
            deps = [dep.strip() for dep in service['depends_on'].split(',') if dep.strip()]
            service_config['depends_on'] = deps

        if network_name:
            service_config['networks'] = [network_name]

        compose['services'][service['name']] = service_config

    if network_name:
        compose['networks'] = {
            network_name: {
                'driver': 'bridge'
            }
        }

    return yaml.dump(compose, default_flow_style=False, sort_keys=False)


def cicd_pipeline_generator():
    st.subheader("CI/CD Pipeline Generator")

    platform = st.selectbox("CI/CD Platform:", ["GitHub Actions", "GitLab CI", "Jenkins", "Azure DevOps"])

    if platform == "GitHub Actions":
        github_actions_generator()
    elif platform == "GitLab CI":
        gitlab_ci_generator()
    elif platform == "Jenkins":
        jenkins_generator()
    elif platform == "Azure DevOps":
        azure_devops_generator()


def github_actions_generator():
    st.subheader("GitHub Actions Workflow")

    col1, col2 = st.columns(2)

    with col1:
        workflow_name = st.text_input("Workflow Name:", "CI/CD Pipeline")
        trigger_events = st.multiselect("Trigger Events:", ["push", "pull_request", "schedule"],
                                        ["push", "pull_request"])
        branches = st.text_input("Branches:", "main, develop")

    with col2:
        language = st.selectbox("Language/Runtime:", ["Node.js", "Python", "Java", "Go", "Docker"])
        test_command = st.text_input("Test Command:", "npm test")
        build_command = st.text_input("Build Command:", "npm run build")

    deploy_to = st.selectbox("Deploy to:", ["None", "Heroku", "AWS", "Vercel", "Netlify"])

    if st.button("Generate GitHub Actions Workflow"):
        workflow = generate_github_actions(workflow_name, trigger_events, branches, language, test_command,
                                           build_command, deploy_to)

        st.subheader("Generated .github/workflows/ci.yml:")
        st.code(workflow, language="yaml")
        download_button(workflow, "ci.yml")


def generate_github_actions(workflow_name, trigger_events, branches, language, test_command, build_command, deploy_to):
    branch_list = [branch.strip() for branch in branches.split(',')]

    workflow = f"""name: {workflow_name}

on:
"""

    for event in trigger_events:
        if event in ["push", "pull_request"]:
            workflow += f"""  {event}:
    branches: {branch_list}
"""
        elif event == "schedule":
            workflow += """  schedule:
    - cron: '0 0 * * 0'  # Weekly on Sunday
"""

    workflow += """
jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

"""

    if language == "Node.js":
        workflow += """    - name: Setup Node.js
      uses: actions/setup-node@v3
      with:
        node-version: '18'
        cache: 'npm'

    - name: Install dependencies
      run: npm ci

"""
    elif language == "Python":
        workflow += """    - name: Setup Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt

"""

    workflow += f"""    - name: Run tests
      run: {test_command}

    - name: Build
      run: {build_command}
"""

    if deploy_to != "None":
        workflow += f"""
  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'

    steps:
    - uses: actions/checkout@v3

    - name: Deploy to {deploy_to}
      # Add deployment steps here
      run: echo "Deploying to {deploy_to}"
"""

    return workflow


def gitlab_ci_generator():
    st.subheader("GitLab CI Configuration")

    language = st.selectbox("Language:", ["Node.js", "Python", "Java", "Docker"], key="gitlab_lang")
    stages = st.multiselect("Pipeline Stages:", ["build", "test", "deploy"], ["build", "test"])

    if st.button("Generate GitLab CI"):
        gitlab_ci = f"""# GitLab CI/CD Pipeline
stages:
{chr(10).join(f'  - {stage}' for stage in stages)}

variables:
  NODE_VERSION: "18"
  PYTHON_VERSION: "3.11"

"""

        if "build" in stages:
            if language == "Node.js":
                gitlab_ci += """build:
  stage: build
  image: node:$NODE_VERSION
  script:
    - npm ci
    - npm run build
  artifacts:
    paths:
      - dist/
    expire_in: 1 hour

"""
            elif language == "Python":
                gitlab_ci += """build:
  stage: build
  image: python:$PYTHON_VERSION
  script:
    - pip install -r requirements.txt
    - python setup.py build

"""

        if "test" in stages:
            gitlab_ci += f"""test:
  stage: test
  image: {'node:$NODE_VERSION' if language == 'Node.js' else 'python:$PYTHON_VERSION'}
  script:
    - {'npm ci && npm test' if language == 'Node.js' else 'pip install -r requirements.txt && python -m pytest'}

"""

        if "deploy" in stages:
            gitlab_ci += """deploy:
  stage: deploy
  script:
    - echo "Deploying application"
  only:
    - main

"""

        st.code(gitlab_ci, language="yaml")
        download_button(gitlab_ci, ".gitlab-ci.yml")


def jenkins_generator():
    st.subheader("Jenkinsfile Generator")

    pipeline_type = st.radio("Pipeline Type:", ["Declarative", "Scripted"])

    if pipeline_type == "Declarative":
        jenkinsfile = """pipeline {
    agent any

    environment {
        NODE_VERSION = '18'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'npm ci'
            }
        }

        stage('Test') {
            steps {
                sh 'npm test'
            }
            post {
                always {
                    publishTestResults testResultsPattern: 'test-results.xml'
                }
            }
        }

        stage('Build') {
            steps {
                sh 'npm run build'
            }
        }

        stage('Deploy') {
            when {
                branch 'main'
            }
            steps {
                sh 'echo "Deploying to production"'
            }
        }
    }

    post {
        always {
            cleanWs()
        }
        failure {
            emailext (
                subject: "Build Failed: ${env.JOB_NAME} - ${env.BUILD_NUMBER}",
                body: "Build failed. Check console output at ${env.BUILD_URL}",
                to: "team@example.com"
            )
        }
    }
}
"""
    else:
        jenkinsfile = """node {
    try {
        stage('Checkout') {
            checkout scm
        }

        stage('Install Dependencies') {
            sh 'npm ci'
        }

        stage('Test') {
            sh 'npm test'
        }

        stage('Build') {
            sh 'npm run build'
        }

        if (env.BRANCH_NAME == 'main') {
            stage('Deploy') {
                sh 'echo "Deploying to production"'
            }
        }
    } catch (Exception e) {
        currentBuild.result = 'FAILURE'
        throw e
    } finally {
        cleanWs()
    }
}
"""

    st.code(jenkinsfile, language="groovy")
    download_button(jenkinsfile, "Jenkinsfile")


def azure_devops_generator():
    st.subheader("Azure DevOps Pipeline")

    azure_pipeline = """# Azure DevOps Pipeline
trigger:
- main
- develop

pool:
  vmImage: 'ubuntu-latest'

variables:
  buildConfiguration: 'Release'
  nodeVersion: '18.x'

stages:
- stage: Build
  displayName: 'Build and Test'
  jobs:
  - job: BuildAndTest
    displayName: 'Build and Test Job'
    steps:
    - task: NodeTool@0
      inputs:
        versionSpec: $(nodeVersion)
      displayName: 'Install Node.js'

    - script: |
        npm ci
        npm run build
        npm test
      displayName: 'npm install, build and test'

    - task: PublishTestResults@2
      condition: succeededOrFailed()
      inputs:
        testRunner: JUnit
        testResultsFiles: '**/test-results.xml'

- stage: Deploy
  displayName: 'Deploy to Production'
  condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/main'))
  jobs:
  - deployment: DeployWeb
    displayName: 'Deploy Web App'
    environment: 'production'
    strategy:
      runOnce:
        deploy:
          steps:
          - script: echo "Deploying to production"
            displayName: 'Deploy Application'
"""

    st.code(azure_pipeline, language="yaml")
    download_button(azure_pipeline, "azure-pipelines.yml")


def package_json_creator():
    st.subheader("Package.json Creator")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Package Name:", "my-app")
        version = st.text_input("Version:", "1.0.0")
        description = st.text_area("Description:", "My awesome application")
        author = st.text_input("Author:", "Your Name")
        license = st.selectbox("License:", ["MIT", "Apache-2.0", "GPL-3.0", "BSD-3-Clause"])

    with col2:
        main_file = st.text_input("Main File:", "index.js")
        repository = st.text_input("Repository URL:")
        keywords = st.text_input("Keywords (comma-separated):", "javascript, node, web")
        private = st.checkbox("Private Package")

    st.subheader("Scripts")
    scripts = {}

    script_cols = st.columns(2)
    with script_cols[0]:
        scripts['start'] = st.text_input("Start Script:", "node index.js")
        scripts['test'] = st.text_input("Test Script:", "jest")
        scripts['build'] = st.text_input("Build Script:", "webpack --mode production")

    with script_cols[1]:
        scripts['dev'] = st.text_input("Dev Script:", "nodemon index.js")
        scripts['lint'] = st.text_input("Lint Script:", "eslint .")
        custom_script = st.text_input("Custom Script (name:command):")

    if custom_script and ':' in custom_script:
        name_cmd = custom_script.split(':', 1)
        scripts[name_cmd[0].strip()] = name_cmd[1].strip()

    st.subheader("Dependencies")
    dependencies = st.text_area("Dependencies (package@version, one per line):", "express@^4.18.0\nlodash@^4.17.0")
    dev_dependencies = st.text_area("Dev Dependencies (package@version, one per line):", "nodemon@^2.0.0\njest@^29.0.0")

    if st.button("Generate package.json"):
        package_json = generate_package_json(
            name, version, description, author, license, main_file,
            repository, keywords, private, scripts, dependencies, dev_dependencies
        )

        st.subheader("Generated package.json:")
        st.code(package_json, language="json")
        download_button(package_json, "package.json")


def generate_package_json(name, version, description, author, license, main_file, repository, keywords, private,
                          scripts, dependencies, dev_dependencies):
    package = {
        "name": name,
        "version": version,
        "description": description,
        "main": main_file,
        "scripts": {k: v for k, v in scripts.items() if v},
        "keywords": [kw.strip() for kw in keywords.split(',') if kw.strip()],
        "author": author,
        "license": license
    }

    if private:
        package["private"] = True

    if repository:
        package["repository"] = {
            "type": "git",
            "url": repository
        }

    if dependencies:
        deps = {}
        for dep in dependencies.split('\n'):
            if '@' in dep and dep.strip():
                pkg_version = dep.strip().split('@')
                if len(pkg_version) == 2:
                    deps[pkg_version[0]] = pkg_version[1]
        if deps:
            package["dependencies"] = deps

    if dev_dependencies:
        dev_deps = {}
        for dep in dev_dependencies.split('\n'):
            if '@' in dep and dep.strip():
                pkg_version = dep.strip().split('@')
                if len(pkg_version) == 2:
                    dev_deps[pkg_version[0]] = pkg_version[1]
        if dev_deps:
            package["devDependencies"] = dev_deps

    return json.dumps(package, indent=2)


def requirements_generator():
    st.subheader("Requirements.txt Generator")

    st.info("This tool helps you create a requirements.txt file for Python projects")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Common Packages")
        common_packages = {
            "Flask": "flask",
            "Django": "django",
            "FastAPI": "fastapi",
            "Requests": "requests",
            "NumPy": "numpy",
            "Pandas": "pandas",
            "Matplotlib": "matplotlib",
            "Scikit-learn": "scikit-learn",
            "SQLAlchemy": "sqlalchemy",
            "Pytest": "pytest"
        }

        selected_packages = []
        for pkg_name, pkg_id in common_packages.items():
            if st.checkbox(pkg_name, key=f"pkg_{pkg_id}"):
                version = st.text_input(f"{pkg_name} version:", "latest", key=f"ver_{pkg_id}")
                selected_packages.append((pkg_id, version))

    with col2:
        st.subheader("Custom Packages")
        custom_packages = st.text_area(
            "Additional packages (one per line):",
            placeholder="package-name==1.0.0\nanother-package>=2.0.0",
            height=200
        )

        include_dev = st.checkbox("Include development dependencies")
        if include_dev:
            dev_packages = st.text_area(
                "Development packages:",
                placeholder="pytest==7.0.0\nblack==22.0.0",
                height=100
            )

    if st.button("Generate requirements.txt"):
        requirements = []

        # Add selected common packages
        for pkg_id, version in selected_packages:
            if version == "latest":
                requirements.append(pkg_id)
            else:
                requirements.append(f"{pkg_id}=={version}")

        # Add custom packages
        if custom_packages:
            for pkg in custom_packages.split('\n'):
                if pkg.strip():
                    requirements.append(pkg.strip())

        requirements_content = '\n'.join(requirements)

        if include_dev and dev_packages:
            requirements_content += "\n\n# Development dependencies\n"
            for pkg in dev_packages.split('\n'):
                if pkg.strip():
                    requirements_content += pkg.strip() + '\n'

        st.subheader("Generated requirements.txt:")
        st.code(requirements_content)
        download_button(requirements_content, "requirements.txt")


def environment_config():
    st.subheader("Environment Configuration Generator")

    config_type = st.selectbox("Configuration Type:", [".env", "config.json", "config.yaml"])

    st.subheader("Environment Variables")

    # Common environment categories
    categories = ["Database", "API Keys", "Application", "Security", "External Services"]

    all_vars = {}

    for category in categories:
        with st.expander(f"{category} Configuration"):
            if category == "Database":
                db_type = st.selectbox("Database Type:", ["PostgreSQL", "MySQL", "MongoDB", "Redis"], key="db_type")
                host = st.text_input("Database Host:", "localhost", key="db_host")
                port = st.number_input("Database Port:", value=5432 if db_type == "PostgreSQL" else 3306, key="db_port")
                name = st.text_input("Database Name:", "myapp", key="db_name")
                user = st.text_input("Database User:", "admin", key="db_user")
                password = st.text_input("Database Password:", "password", type="password", key="db_pass")

                all_vars.update({
                    "DB_TYPE": db_type.lower(),
                    "DB_HOST": host,
                    "DB_PORT": str(port),
                    "DB_NAME": name,
                    "DB_USER": user,
                    "DB_PASSWORD": password
                })

            elif category == "API Keys":
                jwt_secret = st.text_input("JWT Secret:", "your-secret-key", key="jwt_secret")
                api_key = st.text_input("External API Key:", "your-api-key", key="api_key")

                all_vars.update({
                    "JWT_SECRET": jwt_secret,
                    "API_KEY": api_key
                })

            elif category == "Application":
                app_name = st.text_input("Application Name:", "MyApp", key="app_name")
                environment = st.selectbox("Environment:", ["development", "staging", "production"], key="app_env")
                port = st.number_input("Application Port:", value=3000, key="app_port")
                debug = st.selectbox("Debug Mode:", ["true", "false"], key="app_debug")

                all_vars.update({
                    "APP_NAME": app_name,
                    "NODE_ENV": environment,
                    "PORT": str(port),
                    "DEBUG": debug
                })

    # Custom variables
    st.subheader("Custom Variables")
    custom_vars = st.text_area(
        "Additional variables (KEY=value, one per line):",
        placeholder="CUSTOM_SETTING=value\nANOTHER_VAR=123"
    )

    if custom_vars:
        for line in custom_vars.split('\n'):
            if '=' in line and line.strip():
                key, value = line.split('=', 1)
                all_vars[key.strip()] = value.strip()

    if st.button("Generate Configuration"):
        if config_type == ".env":
            config_content = generate_env_file(all_vars)
        elif config_type == "config.json":
            config_content = generate_json_config(all_vars)
        elif config_type == "config.yaml":
            config_content = generate_yaml_config(all_vars)

        st.subheader(f"Generated {config_type}:")
        st.code(config_content, language="bash" if config_type == ".env" else config_type.split('.')[1])
        download_button(config_content, config_type)


def generate_env_file(variables):
    content = "# Environment Configuration\n"
    content += "# Generated automatically\n\n"

    # Group variables by category
    categories = {
        "Application Settings": ["APP_NAME", "NODE_ENV", "PORT", "DEBUG"],
        "Database Configuration": ["DB_TYPE", "DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"],
        "Security": ["JWT_SECRET", "API_KEY"]
    }

    for category, keys in categories.items():
        found_vars = {k: v for k, v in variables.items() if k in keys}
        if found_vars:
            content += f"# {category}\n"
            for key, value in found_vars.items():
                content += f"{key}={value}\n"
            content += "\n"

    # Add remaining variables
    remaining = {k: v for k, v in variables.items() if not any(k in cat_keys for cat_keys in categories.values())}
    if remaining:
        content += "# Other Configuration\n"
        for key, value in remaining.items():
            content += f"{key}={value}\n"

    return content


def generate_json_config(variables):
    config = {}

    # Organize into nested structure
    for key, value in variables.items():
        if key.startswith("DB_"):
            if "database" not in config:
                config["database"] = {}
            config["database"][key.lower().replace("db_", "")] = value
        elif key.startswith("APP_"):
            if "application" not in config:
                config["application"] = {}
            config["application"][key.lower().replace("app_", "")] = value
        else:
            config[key.lower()] = value

    return json.dumps(config, indent=2)


def generate_yaml_config(variables):
    config = {}

    # Organize into nested structure
    for key, value in variables.items():
        if key.startswith("DB_"):
            if "database" not in config:
                config["database"] = {}
            config["database"][key.lower().replace("db_", "")] = value
        elif key.startswith("APP_"):
            if "application" not in config:
                config["application"] = {}
            config["application"][key.lower().replace("app_", "")] = value
        else:
            config[key.lower()] = value

    return yaml.dump(config, default_flow_style=False)
