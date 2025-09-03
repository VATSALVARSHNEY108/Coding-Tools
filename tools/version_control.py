import streamlit as st
import re
from utils.helpers import download_button


def render_tools():
    st.header("📊 Version Control Tools")

    tool_tabs = st.tabs([
        "Git Command Generator", "Gitignore Generator", "Commit Message Generator",
        "Branch Strategy Helper", "Git Hooks Generator", "Release Notes Generator"
    ])

    with tool_tabs[0]:
        git_command_generator()

    with tool_tabs[1]:
        gitignore_generator()

    with tool_tabs[2]:
        commit_message_generator()

    with tool_tabs[3]:
        branch_strategy_helper()

    with tool_tabs[4]:
        git_hooks_generator()

    with tool_tabs[5]:
        release_notes_generator()


def git_command_generator():
    st.subheader("Git Command Generator")

    command_category = st.selectbox(
        "Command Category:",
        ["Basic Operations", "Branching", "Remote Operations", "Stashing", "Rebasing", "Merging", "Tagging",
         "Undoing Changes"]
    )

    if command_category == "Basic Operations":
        basic_git_commands()
    elif command_category == "Branching":
        branching_commands()
    elif command_category == "Remote Operations":
        remote_commands()
    elif command_category == "Stashing":
        stashing_commands()
    elif command_category == "Rebasing":
        rebasing_commands()
    elif command_category == "Merging":
        merging_commands()
    elif command_category == "Tagging":
        tagging_commands()
    elif command_category == "Undoing Changes":
        undoing_commands()


def basic_git_commands():
    st.subheader("Basic Git Operations")

    operation = st.selectbox(
        "Operation:",
        ["Initialize Repository", "Clone Repository", "Add Files", "Commit Changes", "Check Status", "View History"]
    )

    if operation == "Initialize Repository":
        repo_name = st.text_input("Repository Name (optional):", "my-project")

        if st.button("Generate Init Commands"):
            commands = []
            if repo_name:
                commands.append(f"mkdir {repo_name}")
                commands.append(f"cd {repo_name}")
            commands.extend([
                "git init",
                "git config user.name \"Your Name\"",
                "git config user.email \"your.email@example.com\"",
                "echo '# " + (repo_name if repo_name else "My Project") + "' > README.md",
                "git add README.md",
                "git commit -m \"Initial commit\""
            ])

            display_commands(commands, "Repository Initialization")

    elif operation == "Clone Repository":
        repo_url = st.text_input("Repository URL:", "https://github.com/user/repo.git")
        custom_name = st.text_input("Custom Directory Name (optional):")
        clone_depth = st.number_input("Clone Depth (0 for full history):", min_value=0, value=0)

        if st.button("Generate Clone Command"):
            command = f"git clone"
            if clone_depth > 0:
                command += f" --depth {clone_depth}"
            command += f" {repo_url}"
            if custom_name:
                command += f" {custom_name}"

            commands = [command]
            if custom_name:
                commands.append(f"cd {custom_name}")
            elif repo_url:
                repo_name = repo_url.split('/')[-1].replace('.git', '')
                commands.append(f"cd {repo_name}")

            display_commands(commands, "Repository Cloning")

    elif operation == "Add Files":
        add_type = st.selectbox("Add Type:", ["All Changes", "Specific Files", "By Pattern", "Interactive"])

        if add_type == "Specific Files":
            file_list = st.text_area("Files to add (one per line):", "file1.js\nfile2.css\nfolder/file3.html")

            if st.button("Generate Add Commands"):
                files = [f.strip() for f in file_list.split('\n') if f.strip()]
                commands = [f"git add {' '.join(files)}"] if files else []
                display_commands(commands, "Adding Specific Files")

        elif add_type == "By Pattern":
            pattern = st.text_input("File Pattern:", "*.js")

            if st.button("Generate Add Command"):
                commands = [f"git add {pattern}"]
                display_commands(commands, "Adding Files by Pattern")

        elif add_type == "Interactive":
            if st.button("Generate Interactive Add Command"):
                commands = ["git add -i"]
                display_commands(commands, "Interactive Add",
                                 "This will open an interactive menu for adding files")

        else:  # All Changes
            if st.button("Generate Add All Command"):
                commands = ["git add ."]
                display_commands(commands, "Adding All Changes")

    elif operation == "Commit Changes":
        commit_message = st.text_input("Commit Message:", "Update feature implementation")
        amend_commit = st.checkbox("Amend last commit")
        skip_hooks = st.checkbox("Skip pre-commit hooks")

        if st.button("Generate Commit Command"):
            command = "git commit"
            if amend_commit:
                command += " --amend"
            if skip_hooks:
                command += " --no-verify"
            command += f" -m \"{commit_message}\""

            commands = [command]
            display_commands(commands, "Committing Changes")


def branching_commands():
    st.subheader("Git Branching Commands")

    operation = st.selectbox(
        "Branching Operation:",
        ["Create Branch", "Switch Branch", "List Branches", "Delete Branch", "Rename Branch", "Track Remote Branch"]
    )

    if operation == "Create Branch":
        branch_name = st.text_input("New Branch Name:", "feature/new-feature")
        from_branch = st.text_input("Create from branch (optional):", "main")
        switch_immediately = st.checkbox("Switch to new branch immediately", value=True)

        if st.button("Generate Branch Commands"):
            commands = []
            if switch_immediately:
                if from_branch:
                    commands.append(f"git checkout -b {branch_name} {from_branch}")
                else:
                    commands.append(f"git checkout -b {branch_name}")
            else:
                if from_branch:
                    commands.append(f"git branch {branch_name} {from_branch}")
                else:
                    commands.append(f"git branch {branch_name}")

            display_commands(commands, "Creating Branch")

    elif operation == "Switch Branch":
        branch_name = st.text_input("Branch Name:", "main")
        create_if_missing = st.checkbox("Create if doesn't exist")

        if st.button("Generate Switch Command"):
            if create_if_missing:
                command = f"git checkout -b {branch_name}"
            else:
                command = f"git checkout {branch_name}"

            commands = [command]
            display_commands(commands, "Switching Branch")

    elif operation == "List Branches":
        list_type = st.selectbox("List Type:", ["Local Only", "Remote Only", "All Branches"])

        if st.button("Generate List Command"):
            if list_type == "Remote Only":
                commands = ["git branch -r"]
            elif list_type == "All Branches":
                commands = ["git branch -a"]
            else:
                commands = ["git branch"]

            display_commands(commands, "Listing Branches")

    elif operation == "Delete Branch":
        branch_name = st.text_input("Branch to Delete:", "feature/old-feature")
        force_delete = st.checkbox("Force delete (even if not merged)")
        delete_remote = st.checkbox("Also delete remote branch")

        if st.button("Generate Delete Commands"):
            commands = []
            if force_delete:
                commands.append(f"git branch -D {branch_name}")
            else:
                commands.append(f"git branch -d {branch_name}")

            if delete_remote:
                commands.append(f"git push origin --delete {branch_name}")

            display_commands(commands, "Deleting Branch")


def remote_commands():
    st.subheader("Remote Repository Commands")

    operation = st.selectbox(
        "Remote Operation:",
        ["Add Remote", "List Remotes", "Fetch", "Pull", "Push", "Remove Remote"]
    )

    if operation == "Add Remote":
        remote_name = st.text_input("Remote Name:", "origin")
        remote_url = st.text_input("Remote URL:", "https://github.com/user/repo.git")

        if st.button("Generate Add Remote Command"):
            commands = [f"git remote add {remote_name} {remote_url}"]
            display_commands(commands, "Adding Remote")

    elif operation == "Push":
        remote_name = st.text_input("Remote Name:", "origin")
        branch_name = st.text_input("Branch Name:", "main")
        set_upstream = st.checkbox("Set upstream (-u)", value=True)
        force_push = st.checkbox("Force push (--force)")

        if st.button("Generate Push Command"):
            command = f"git push"
            if set_upstream:
                command += " -u"
            if force_push:
                command += " --force"
            command += f" {remote_name} {branch_name}"

            commands = [command]
            display_commands(commands, "Pushing to Remote")

    elif operation == "Pull":
        remote_name = st.text_input("Remote Name:", "origin")
        branch_name = st.text_input("Branch Name:", "main")
        rebase = st.checkbox("Rebase instead of merge")

        if st.button("Generate Pull Command"):
            command = f"git pull"
            if rebase:
                command += " --rebase"
            command += f" {remote_name} {branch_name}"

            commands = [command]
            display_commands(commands, "Pulling from Remote")


def stashing_commands():
    st.subheader("Git Stashing Commands")

    operation = st.selectbox(
        "Stash Operation:",
        ["Stash Changes", "List Stashes", "Apply Stash", "Pop Stash", "Drop Stash", "Clear All Stashes"]
    )

    if operation == "Stash Changes":
        stash_message = st.text_input("Stash Message (optional):", "Work in progress")
        include_untracked = st.checkbox("Include untracked files (-u)")
        include_ignored = st.checkbox("Include ignored files (-a)")
        keep_index = st.checkbox("Keep staged changes (--keep-index)")

        if st.button("Generate Stash Command"):
            command = "git stash"
            if include_ignored:
                command += " -a"
            elif include_untracked:
                command += " -u"
            if keep_index:
                command += " --keep-index"
            if stash_message:
                command += f" -m \"{stash_message}\""

            commands = [command]
            display_commands(commands, "Stashing Changes")

    elif operation == "Apply Stash":
        stash_ref = st.text_input("Stash Reference (optional):", "stash@{0}")

        if st.button("Generate Apply Command"):
            command = "git stash apply"
            if stash_ref:
                command += f" {stash_ref}"

            commands = [command]
            display_commands(commands, "Applying Stash")


def commit_message_generator():
    st.subheader("Commit Message Generator")

    message_format = st.selectbox(
        "Message Format:",
        ["Conventional Commits", "Custom Format", "Simple Description"]
    )

    if message_format == "Conventional Commits":
        conventional_commit_generator()
    elif message_format == "Custom Format":
        custom_commit_generator()
    else:
        simple_commit_generator()


def conventional_commit_generator():
    st.subheader("Conventional Commits Format")

    col1, col2 = st.columns(2)

    with col1:
        commit_type = st.selectbox(
            "Type:",
            ["feat", "fix", "docs", "style", "refactor", "test", "chore", "perf", "ci", "build"]
        )

        scope = st.text_input("Scope (optional):", "auth")
        breaking_change = st.checkbox("Breaking Change")

    with col2:
        description = st.text_input("Description:", "add user authentication")

        body = st.text_area("Body (optional):",
                            "Implement JWT-based authentication system\nwith login and registration endpoints")

        footer = st.text_area("Footer (optional):", "Closes #123")

    if st.button("Generate Commit Message"):
        # Build commit message
        message = commit_type
        if scope:
            message += f"({scope})"
        if breaking_change:
            message += "!"
        message += f": {description}"

        if body:
            message += f"\n\n{body}"

        if footer:
            message += f"\n\n{footer}"

        st.subheader("Generated Commit Message:")
        st.code(message)

        # Generate git command
        git_command = f'git commit -m "{message.split(chr(10))[0]}"'
        if body or footer:
            # For multi-line messages, show alternative approaches
            st.subheader("Git Command Options:")
            st.code(git_command)
            st.write("**For multi-line messages:**")
            st.code("git commit  # Opens editor for full message")
        else:
            st.subheader("Git Command:")
            st.code(git_command)

        download_button(message, "commit_message.txt")


def simple_commit_generator():
    st.subheader("Simple Commit Message")

    action = st.selectbox("Action:", ["Add", "Update", "Fix", "Remove", "Refactor", "Improve"])
    subject = st.text_input("What was changed:", "user authentication")

    if st.button("Generate Simple Message"):
        message = f"{action} {subject}"

        st.subheader("Generated Commit Message:")
        st.code(message)

        git_command = f'git commit -m "{message}"'
        st.subheader("Git Command:")
        st.code(git_command)


def gitignore_generator():
    st.subheader(".gitignore Generator")

    # Predefined templates
    st.subheader("Select Templates")

    templates = {
        "Node.js": [
            "node_modules/", "npm-debug.log*", "yarn-debug.log*", "yarn-error.log*",
            ".env", ".env.local", ".env.production", "dist/", "build/", ".DS_Store"
        ],
        "Python": [
            "__pycache__/", "*.py[cod]", "*$py.class", "*.so", ".Python", "build/",
            "develop-eggs/", "dist/", "downloads/", "eggs/", ".eggs/", "lib/", "lib64/",
            "parts/", "sdist/", "var/", "wheels/", "*.egg-info/", ".installed.cfg",
            "*.egg", "MANIFEST", ".env", ".venv", "env/", "venv/"
        ],
        "Java": [
            "*.class", "*.jar", "*.war", "*.ear", "*.zip", "*.tar.gz", "*.rar",
            "target/", ".mvn/", "mvnw", "mvnw.cmd", ".gradle/", "build/",
            "gradle-app.setting", "!gradle-wrapper.jar", ".gradletasknamecache"
        ],
        "React": [
            "node_modules/", "build/", ".env", ".env.local", ".env.development.local",
            ".env.test.local", ".env.production.local", "npm-debug.log*",
            "yarn-debug.log*", "yarn-error.log*"
        ],
        "Vue.js": [
            "node_modules/", "dist/", ".env", ".env.local", ".env.*.local",
            "npm-debug.log*", "yarn-debug.log*", "yarn-error.log*", ".DS_Store"
        ],
        "Django": [
            "*.pyc", "__pycache__/", "local_settings.py", "db.sqlite3", "media/",
            "staticfiles/", ".env", "venv/", "env/"
        ],
        "Unity": [
            "Library/", "Temp/", "Obj/", "Build/", "Builds/", "UserSettings/",
            "MemoryCaptures/", "Logs/", "*.tmp", "*.user", "*.userprefs",
            "*.pidb", "*.booproj", "*.svd", "*.pdb", "*.mdb", "*.opendb", "*.VC.db"
        ],
        "iOS": [
            "Build/", "DerivedData/", "*.pbxuser", "!default.pbxuser",
            "*.mode1v3", "!default.mode1v3", "*.mode2v3", "!default.mode2v3",
            "*.perspectivev3", "!default.perspectivev3", "xcuserdata/",
            "*.xccheckout", "*.moved-aside", "*.xcuserstate", "*.xcscmblueprint"
        ],
        "Android": [
            "*.iml", ".gradle", "local.properties", ".idea/", ".DS_Store",
            "build/", "captures/", ".externalNativeBuild", ".cxx"
        ]
    }

    selected_templates = st.multiselect("Choose Templates:", list(templates.keys()))

    # Common files section
    st.subheader("Common Files to Ignore")

    common_options = {
        "OS Files": [".DS_Store", "Thumbs.db", "*.tmp", "*.swp", "*.swo"],
        "IDE Files": [".vscode/", ".idea/", "*.sublime-project", "*.sublime-workspace"],
        "Log Files": ["*.log", "logs/", "npm-debug.log*", "yarn-debug.log*"],
        "Environment Files": [".env", ".env.local", ".env.*.local"],
        "Dependency Directories": ["node_modules/", "vendor/", "packages/"],
        "Build Outputs": ["dist/", "build/", "out/", "target/"]
    }

    selected_common = st.multiselect("Common Ignores:", list(common_options.keys()))

    # Custom entries
    st.subheader("Custom Entries")
    custom_entries = st.text_area(
        "Custom files/patterns to ignore (one per line):",
        "config/secrets.json\n*.backup\ntemp/"
    )

    if st.button("Generate .gitignore"):
        gitignore_content = generate_gitignore_content(templates, selected_templates, common_options, selected_common,
                                                       custom_entries)

        st.subheader("Generated .gitignore:")
        st.code(gitignore_content)
        download_button(gitignore_content, ".gitignore")


def generate_gitignore_content(templates, selected_templates, common_options, selected_common, custom_entries):
    content = "# Generated .gitignore file\n\n"

    # Add selected templates
    for template in selected_templates:
        if template in templates:
            content += f"# {template}\n"
            for item in templates[template]:
                content += f"{item}\n"
            content += "\n"

    # Add common files
    for common_category in selected_common:
        if common_category in common_options:
            content += f"# {common_category}\n"
            for item in common_options[common_category]:
                content += f"{item}\n"
            content += "\n"

    # Add custom entries
    if custom_entries.strip():
        content += "# Custom\n"
        for line in custom_entries.split('\n'):
            if line.strip():
                content += f"{line.strip()}\n"
        content += "\n"

    return content


def branch_strategy_helper():
    st.subheader("Git Branch Strategy Helper")

    strategy = st.selectbox(
        "Branching Strategy:",
        ["Git Flow", "GitHub Flow", "GitLab Flow", "Feature Branch Workflow"]
    )

    if strategy == "Git Flow":
        git_flow_strategy()
    elif strategy == "GitHub Flow":
        github_flow_strategy()
    elif strategy == "GitLab Flow":
        gitlab_flow_strategy()
    elif strategy == "Feature Branch Workflow":
        feature_branch_strategy()


def git_flow_strategy():
    st.subheader("Git Flow Strategy")

    st.info("""
    Git Flow uses two main branches:
    - **main/master**: Production-ready code
    - **develop**: Integration branch for features

    Supporting branches:
    - **feature/**: New features
    - **release/**: Release preparation
    - **hotfix/**: Critical fixes
    """)

    operation = st.selectbox(
        "Git Flow Operation:",
        ["Initialize Git Flow", "Start Feature", "Finish Feature", "Start Release", "Start Hotfix"]
    )

    if operation == "Initialize Git Flow":
        if st.button("Generate Git Flow Init Commands"):
            commands = [
                "git flow init",
                "# Follow the prompts to set branch names",
                "# Default: main/master, develop, feature/, release/, hotfix/"
            ]
            display_commands(commands, "Git Flow Initialization")

    elif operation == "Start Feature":
        feature_name = st.text_input("Feature Name:", "user-authentication")

        if st.button("Generate Feature Start Commands"):
            commands = [
                f"git flow feature start {feature_name}",
                f"# This creates and switches to feature/{feature_name}",
                "# Make your changes and commits",
                f"git add .",
                f"git commit -m \"feat: implement {feature_name}\""
            ]
            display_commands(commands, "Starting Feature Branch")

    elif operation == "Finish Feature":
        feature_name = st.text_input("Feature Name:", "user-authentication")

        if st.button("Generate Feature Finish Commands"):
            commands = [
                f"git flow feature finish {feature_name}",
                "# This merges feature into develop and deletes the feature branch",
                "git push origin develop"
            ]
            display_commands(commands, "Finishing Feature Branch")


def github_flow_strategy():
    st.subheader("GitHub Flow Strategy")

    st.info("""
    GitHub Flow is simpler:
    - **main**: Always deployable
    - **feature branches**: Short-lived branches for features

    Workflow:
    1. Create branch from main
    2. Make changes and commit
    3. Open Pull Request
    4. Review and merge
    """)

    feature_name = st.text_input("Feature/Branch Name:", "add-login-page")

    if st.button("Generate GitHub Flow Commands"):
        commands = [
            "git checkout main",
            "git pull origin main",
            f"git checkout -b {feature_name}",
            "# Make your changes",
            "git add .",
            f"git commit -m \"Add {feature_name.replace('-', ' ')}\"",
            f"git push -u origin {feature_name}",
            "# Open Pull Request on GitHub",
            "# After review and approval, merge PR",
            "# Delete branch after merge"
        ]
        display_commands(commands, "GitHub Flow Workflow")


def feature_branch_strategy():
    st.subheader("Feature Branch Workflow")

    feature_name = st.text_input("Feature Name:", "shopping-cart")
    base_branch = st.text_input("Base Branch:", "main")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Creating Feature Branch:**")
        if st.button("Generate Create Commands"):
            commands = [
                f"git checkout {base_branch}",
                f"git pull origin {base_branch}",
                f"git checkout -b feature/{feature_name}",
                "# Work on your feature",
                "git add .",
                f"git commit -m \"Add {feature_name} functionality\"",
                f"git push -u origin feature/{feature_name}"
            ]
            display_commands(commands, "Creating Feature Branch")

    with col2:
        st.write("**Merging Feature Branch:**")
        if st.button("Generate Merge Commands"):
            commands = [
                f"git checkout {base_branch}",
                f"git pull origin {base_branch}",
                f"git merge feature/{feature_name}",
                f"git push origin {base_branch}",
                f"git branch -d feature/{feature_name}",
                f"git push origin --delete feature/{feature_name}"
            ]
            display_commands(commands, "Merging Feature Branch")


def git_hooks_generator():
    st.subheader("Git Hooks Generator")

    hook_type = st.selectbox(
        "Hook Type:",
        ["pre-commit", "pre-push", "commit-msg", "post-commit", "pre-receive", "post-receive"]
    )

    if hook_type == "pre-commit":
        pre_commit_hook()
    elif hook_type == "pre-push":
        pre_push_hook()
    elif hook_type == "commit-msg":
        commit_msg_hook()
    else:
        generic_hook(hook_type)


def pre_commit_hook():
    st.subheader("Pre-commit Hook")

    checks = st.multiselect(
        "Include Checks:",
        ["Lint JavaScript/TypeScript", "Format with Prettier", "Run Tests", "Check for Secrets", "Lint Python",
         "Format Python with Black"]
    )

    if st.button("Generate Pre-commit Hook"):
        hook_content = """#!/bin/sh
# Pre-commit hook
set -e

echo "Running pre-commit checks..."

"""

        if "Lint JavaScript/TypeScript" in checks:
            hook_content += """
# Lint JavaScript/TypeScript files
echo "Linting JavaScript/TypeScript..."
npm run lint
if [ $? -ne 0 ]; then
    echo "Linting failed. Please fix the issues before committing."
    exit 1
fi
"""

        if "Format with Prettier" in checks:
            hook_content += """
# Format with Prettier
echo "Formatting with Prettier..."
npm run format:check
if [ $? -ne 0 ]; then
    echo "Code formatting issues found. Run 'npm run format' to fix."
    exit 1
fi
"""

        if "Run Tests" in checks:
            hook_content += """
# Run tests
echo "Running tests..."
npm test
if [ $? -ne 0 ]; then
    echo "Tests failed. Please fix before committing."
    exit 1
fi
"""

        if "Check for Secrets" in checks:
            hook_content += """
# Check for potential secrets
echo "Checking for secrets..."
if git diff --cached --name-only | xargs grep -l "password\|secret\|key\|token" > /dev/null; then
    echo "Potential secrets found in staged files. Please review."
    exit 1
fi
"""

        if "Lint Python" in checks:
            hook_content += """
# Lint Python files
echo "Linting Python files..."
python -m flake8 .
if [ $? -ne 0 ]; then
    echo "Python linting failed. Please fix the issues."
    exit 1
fi
"""

        if "Format Python with Black" in checks:
            hook_content += """
# Check Python formatting with Black
echo "Checking Python formatting..."
python -m black --check .
if [ $? -ne 0 ]; then
    echo "Python formatting issues found. Run 'black .' to fix."
    exit 1
fi
"""

        hook_content += """
echo "All pre-commit checks passed!"
exit 0
"""

        st.subheader("Generated Pre-commit Hook:")
        st.code(hook_content, language="bash")

        st.subheader("Installation Instructions:")
        install_instructions = """# Save the hook to .git/hooks/pre-commit
# Make it executable
chmod +x .git/hooks/pre-commit

# Alternative: Use pre-commit framework
pip install pre-commit
# Create .pre-commit-config.yaml and run:
pre-commit install"""

        st.code(install_instructions, language="bash")

        download_button(hook_content, "pre-commit")


def pre_push_hook():
    st.subheader("Pre-push Hook")

    checks = st.multiselect(
        "Include Checks:",
        ["Run Full Test Suite", "Build Check", "Security Scan", "Coverage Check"]
    )

    if st.button("Generate Pre-push Hook"):
        hook_content = """#!/bin/sh
# Pre-push hook
set -e

echo "Running pre-push checks..."

"""

        if "Run Full Test Suite" in checks:
            hook_content += """
# Run full test suite
echo "Running full test suite..."
npm run test:full
if [ $? -ne 0 ]; then
    echo "Test suite failed. Push aborted."
    exit 1
fi
"""

        if "Build Check" in checks:
            hook_content += """
# Build check
echo "Checking if project builds..."
npm run build
if [ $? -ne 0 ]; then
    echo "Build failed. Push aborted."
    exit 1
fi
"""

        hook_content += """
echo "All pre-push checks passed!"
exit 0
"""

        st.code(hook_content, language="bash")
        download_button(hook_content, "pre-push")


def commit_msg_hook():
    st.subheader("Commit Message Hook")

    validation_type = st.selectbox(
        "Validation Type:",
        ["Conventional Commits", "Custom Pattern", "Minimum Length"]
    )

    if st.button("Generate Commit Message Hook"):
        if validation_type == "Conventional Commits":
            hook_content = """#!/bin/sh
# Commit message validation for Conventional Commits
commit_regex='^(feat|fix|docs|style|refactor|test|chore)(\(.+\))?: .{1,50}'

if ! grep -qE "$commit_regex" "$1"; then
    echo "Invalid commit message format!"
    echo "Expected format: type(scope): description"
    echo "Types: feat, fix, docs, style, refactor, test, chore"
    echo "Example: feat(auth): add user login"
    exit 1
fi
"""

        elif validation_type == "Minimum Length":
            min_length = st.number_input("Minimum message length:", min_value=10, value=20)
            hook_content = f"""#!/bin/sh
# Commit message minimum length validation
commit_msg=$(cat "$1")
msg_length=${{#commit_msg}}

if [ $msg_length -lt {min_length} ]; then
    echo "Commit message too short. Minimum {min_length} characters required."
    echo "Current length: $msg_length"
    exit 1
fi
"""

        st.code(hook_content, language="bash")
        download_button(hook_content, "commit-msg")


def generic_hook(hook_type):
    st.subheader(f"{hook_type} Hook")

    hook_content = f"""#!/bin/sh
# {hook_type} hook
# Add your custom logic here

echo "Executing {hook_type} hook..."

# Your custom commands here
# exit 1  # Uncomment to prevent the git operation
exit 0
"""

    st.code(hook_content, language="bash")
    download_button(hook_content, hook_type)


def release_notes_generator():
    st.subheader("Release Notes Generator")

    st.info("Generate release notes from git commit messages")

    col1, col2 = st.columns(2)

    with col1:
        version = st.text_input("Version:", "v1.2.0")
        previous_version = st.text_input("Previous Version:", "v1.1.0")
        release_date = st.date_input("Release Date:")

    with col2:
        include_commits = st.checkbox("Include commit details", value=True)
        group_by_type = st.checkbox("Group by commit type", value=True)
        include_authors = st.checkbox("Include authors", value=True)

    # Manual commit input (since we can't access git directly)
    st.subheader("Commit Messages")
    commits_input = st.text_area(
        "Paste commit messages (one per line):",
        """feat(auth): add user registration endpoint
fix(ui): resolve mobile responsive issues
docs: update API documentation
feat(payment): integrate Stripe payment gateway
fix(security): patch XSS vulnerability
chore: update dependencies""",
        height=200
    )

    if st.button("Generate Release Notes"):
        release_notes = generate_release_notes_content(
            version, previous_version, release_date, commits_input,
            include_commits, group_by_type, include_authors
        )

        st.subheader("Generated Release Notes:")
        st.code(release_notes, language="markdown")
        download_button(release_notes, f"release_notes_{version}.md")


def generate_release_notes_content(version, prev_version, release_date, commits_input, include_commits, group_by_type,
                                   include_authors):
    notes = f"# Release Notes - {version}\n\n"
    notes += f"**Release Date:** {release_date}\n"
    if prev_version:
        notes += f"**Previous Version:** {prev_version}\n"
    notes += "\n"

    # Parse commits
    commits = []
    for line in commits_input.split('\n'):
        if line.strip():
            commits.append(parse_commit_message(line.strip()))

    if group_by_type:
        # Group commits by type
        commit_groups = {}
        for commit in commits:
            commit_type = commit['type'] or 'other'
            if commit_type not in commit_groups:
                commit_groups[commit_type] = []
            commit_groups[commit_type].append(commit)

        # Define type order and labels
        type_labels = {
            'feat': '🚀 Features',
            'fix': '🐛 Bug Fixes',
            'docs': '📚 Documentation',
            'style': '💄 Style',
            'refactor': '♻️ Refactoring',
            'test': '✅ Tests',
            'chore': '🔧 Maintenance',
            'perf': '⚡ Performance',
            'ci': '👷 CI/CD',
            'build': '📦 Build',
            'other': '📝 Other'
        }

        for commit_type in ['feat', 'fix', 'docs', 'style', 'refactor', 'test', 'chore', 'perf', 'ci', 'build',
                            'other']:
            if commit_type in commit_groups:
                notes += f"## {type_labels[commit_type]}\n\n"
                for commit in commit_groups[commit_type]:
                    notes += f"- {commit['description']}"
                    if commit['scope']:
                        notes += f" ({commit['scope']})"
                    if include_authors and commit['author']:
                        notes += f" - {commit['author']}"
                    notes += "\n"
                notes += "\n"

    else:
        # Simple list
        notes += "## Changes\n\n"
        for commit in commits:
            notes += f"- {commit['description']}"
            if include_authors and commit['author']:
                notes += f" - {commit['author']}"
            notes += "\n"
        notes += "\n"

    # Add statistics
    notes += "## Statistics\n\n"
    notes += f"- Total commits: {len(commits)}\n"

    if group_by_type:
        type_counts = {}
        for commit in commits:
            commit_type = commit['type'] or 'other'
            type_counts[commit_type] = type_counts.get(commit_type, 0) + 1

        for commit_type, count in type_counts.items():
            type_label = type_labels.get(commit_type, commit_type.title())
            notes += f"- {type_label}: {count}\n"

    # Add contributors
    if include_authors:
        authors = set(commit['author'] for commit in commits if commit['author'])
        if authors:
            notes += f"- Contributors: {len(authors)}\n"
            notes += "\n## Contributors\n\n"
            for author in sorted(authors):
                notes += f"- {author}\n"

    return notes


def parse_commit_message(commit_msg):
    # Try to parse conventional commit format
    conventional_pattern = r'^(\w+)(\(([^)]+)\))?: (.+)$'
    match = re.match(conventional_pattern, commit_msg)

    if match:
        return {
            'type': match.group(1),
            'scope': match.group(3),
            'description': match.group(4),
            'author': None  # Would need git log to get actual author
        }
    else:
        return {
            'type': None,
            'scope': None,
            'description': commit_msg,
            'author': None
        }


def display_commands(commands, title, description=None):
    st.subheader(f"Generated Commands: {title}")

    if description:
        st.info(description)

    command_text = '\n'.join(commands)
    st.code(command_text, language="bash")

    download_button(command_text, f"{title.lower().replace(' ', '_')}_commands.sh")


def rebasing_commands():
    st.subheader("Git Rebasing Commands")

    operation = st.selectbox(
        "Rebase Operation:",
        ["Interactive Rebase", "Rebase onto Branch", "Continue Rebase", "Abort Rebase"]
    )

    if operation == "Interactive Rebase":
        num_commits = st.number_input("Number of commits to rebase:", min_value=1, value=3)

        if st.button("Generate Interactive Rebase Command"):
            commands = [
                f"git rebase -i HEAD~{num_commits}",
                "# This opens an editor where you can:",
                "# - pick: use commit as-is",
                "# - reword: use commit, but edit message",
                "# - edit: use commit, but stop for amending",
                "# - squash: use commit, but meld into previous commit",
                "# - fixup: like squash, but discard commit message",
                "# - drop: remove commit"
            ]
            display_commands(commands, "Interactive Rebase")

    elif operation == "Rebase onto Branch":
        target_branch = st.text_input("Target Branch:", "main")

        if st.button("Generate Rebase Command"):
            commands = [
                f"git rebase {target_branch}",
                "# If there are conflicts:",
                "# 1. Resolve conflicts in files",
                "# 2. git add <resolved-files>",
                "# 3. git rebase --continue"
            ]
            display_commands(commands, "Rebase onto Branch")


def merging_commands():
    st.subheader("Git Merging Commands")

    operation = st.selectbox(
        "Merge Operation:",
        ["Merge Branch", "Fast-forward Merge", "No Fast-forward Merge", "Squash Merge"]
    )

    source_branch = st.text_input("Source Branch:", "feature/new-feature")

    if operation == "Merge Branch":
        if st.button("Generate Merge Commands"):
            commands = [
                "git checkout main",
                f"git merge {source_branch}",
                "# If there are conflicts:",
                "# 1. Resolve conflicts in files",
                "# 2. git add <resolved-files>",
                "# 3. git commit"
            ]
            display_commands(commands, "Standard Merge")

    elif operation == "No Fast-forward Merge":
        if st.button("Generate No-FF Merge Commands"):
            commands = [
                "git checkout main",
                f"git merge --no-ff {source_branch}",
                "# This creates a merge commit even if fast-forward is possible"
            ]
            display_commands(commands, "No Fast-forward Merge")

    elif operation == "Squash Merge":
        if st.button("Generate Squash Merge Commands"):
            commands = [
                "git checkout main",
                f"git merge --squash {source_branch}",
                "git commit -m \"feat: merge {source_branch} features\"",
                "# This combines all commits from the branch into one"
            ]
            display_commands(commands, "Squash Merge")


def tagging_commands():
    st.subheader("Git Tagging Commands")

    operation = st.selectbox(
        "Tag Operation:",
        ["Create Lightweight Tag", "Create Annotated Tag", "List Tags", "Push Tags", "Delete Tag"]
    )

    if operation == "Create Lightweight Tag":
        tag_name = st.text_input("Tag Name:", "v1.0.0")

        if st.button("Generate Lightweight Tag Command"):
            commands = [f"git tag {tag_name}"]
            display_commands(commands, "Create Lightweight Tag")

    elif operation == "Create Annotated Tag":
        tag_name = st.text_input("Tag Name:", "v1.0.0")
        tag_message = st.text_input("Tag Message:", "Release version 1.0.0")

        if st.button("Generate Annotated Tag Command"):
            commands = [f"git tag -a {tag_name} -m \"{tag_message}\""]
            display_commands(commands, "Create Annotated Tag")

    elif operation == "Push Tags":
        push_all = st.checkbox("Push all tags")
        tag_name = st.text_input("Specific Tag Name (if not pushing all):", "v1.0.0")

        if st.button("Generate Push Tag Commands"):
            if push_all:
                commands = ["git push origin --tags"]
            else:
                commands = [f"git push origin {tag_name}"]
            display_commands(commands, "Push Tags")


def undoing_commands():
    st.subheader("Undoing Changes Commands")

    operation = st.selectbox(
        "Undo Operation:",
        ["Undo Last Commit", "Undo Changes to File", "Reset to Previous Commit", "Revert Commit"]
    )

    if operation == "Undo Last Commit":
        keep_changes = st.radio("Keep changes:", ["Yes (soft reset)", "No (hard reset)"])

        if st.button("Generate Undo Commit Command"):
            if keep_changes == "Yes (soft reset)":
                commands = [
                    "git reset --soft HEAD~1",
                    "# Changes remain staged"
                ]
            else:
                commands = [
                    "git reset --hard HEAD~1",
                    "# WARNING: This will permanently delete changes!"
                ]
            display_commands(commands, "Undo Last Commit")

    elif operation == "Undo Changes to File":
        file_name = st.text_input("File Name:", "src/app.js")

        if st.button("Generate Undo File Changes Command"):
            commands = [
                f"git checkout -- {file_name}",
                "# This restores the file to the last committed state"
            ]
            display_commands(commands, "Undo File Changes")

    elif operation == "Revert Commit":
        commit_hash = st.text_input("Commit Hash:", "abc1234")

        if st.button("Generate Revert Command"):
            commands = [
                f"git revert {commit_hash}",
                "# This creates a new commit that undoes the specified commit"
            ]
            display_commands(commands, "Revert Commit")


def custom_commit_generator():
    st.subheader("Custom Commit Format")

    format_template = st.text_input(
        "Commit Format Template:",
        "[{type}] {description} - {ticket}"
    )

    st.write("Available placeholders: {type}, {description}, {ticket}, {scope}")

    commit_type = st.text_input("Type:", "FEATURE")
    description = st.text_input("Description:", "Add user authentication")
    ticket = st.text_input("Ticket/Issue:", "PROJ-123")
    scope = st.text_input("Scope:", "auth")

    if st.button("Generate Custom Message"):
        message = format_template.format(
            type=commit_type,
            description=description,
            ticket=ticket,
            scope=scope
        )

        st.subheader("Generated Commit Message:")
        st.code(message)

        git_command = f'git commit -m "{message}"'
        st.subheader("Git Command:")
        st.code(git_command)
