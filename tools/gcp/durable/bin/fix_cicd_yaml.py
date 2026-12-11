import sys
p = sys.argv[1]
s = open(p).read()
a = s.index("- id: 'branch name'")
b = s.index("```\n", a)
new = r"""- id: 'branch name'
  name: gcr.io/cloud-builders/git
  entrypoint: 'sh'
  env:
  - 'REF=$_REF'
  args:
  - '-c'
  - |
      branch="$${REF#refs/heads/}"
      git checkout "$${branch}"
      echo "***********************"
      git branch --show-current
      echo "***********************"

- id: 'tf init'
  name: 'hashicorp/terraform:1.0.0'
  entrypoint: 'sh'
  env:
  - 'REF=$_REF'
  args:
  - '-c'
  - |
      case "$${REF}" in
        refs/heads/dev|refs/heads/prod)
          cd "environments/$${REF#refs/heads/}"
          terraform init
          ;;
        *)
          for dir in environments/*/
          do
            cd "$${dir}"
            env=$${dir%*/}
            env=$${env#*/}
            echo ""
            echo "*************** TERRAFORM INIT ******************"
            echo "******* At environment: $${env} ********"
            echo "*************************************************"
            terraform init || exit 1
            cd ../../
          done
          ;;
      esac

- id: 'tf plan'
  name: 'hashicorp/terraform:1.0.0'
  entrypoint: 'sh'
  env:
  - 'REF=$_REF'
  args:
  - '-c'
  - |
      case "$${REF}" in
        refs/heads/dev|refs/heads/prod)
          cd "environments/$${REF#refs/heads/}"
          terraform plan
          ;;
        *)
          for dir in environments/*/
          do
            cd "$${dir}"
            env=$${dir%*/}
            env=$${env#*/}
            echo ""
            echo "*************** TERRAFOM PLAN ******************"
            echo "******* At environment: $${env} ********"
            echo "*************************************************"
            terraform plan || exit 1
            cd ../../
          done
          ;;
      esac

- id: 'tf apply'
  name: 'hashicorp/terraform:1.0.0'
  entrypoint: 'sh'
  env:
  - 'REF=$_REF'
  args:
  - '-c'
  - |
      case "$${REF}" in
        refs/heads/dev|refs/heads/prod)
          cd "environments/$${REF#refs/heads/}"
          terraform apply -auto-approve
          ;;
        *)
          echo "***************************** SKIPPING APPLYING *******************************"
          echo "Ref '$${REF}' does not represent an official environment."
          echo "*******************************************************************************"
          ;;
      esac
"""
s = s[:a] + new + s[b:]
h = "### Build configuration (`cloudbuild.yaml`, in the `dev` branch)\n\n"
k = s.index(h) + len(h)
s = s[:k] + ("Adapted (not in the official docs): the webhook value `_REF` is passed to each step as the environment "
             "variable `REF` instead of being substituted into the shell script, shell variables are written with `$$` "
             "so Cloud Build does not treat them as substitutions, and only the full refs `refs/heads/dev` and "
             "`refs/heads/prod` select an environment directory (see Notes).\n\n") + s[k:]
anchor = "- Corrected from the official docs: the source runs `git remote add google"
add = ("- Corrected from the official docs: the source steps run `branch=$(basename \"$_REF\")` and then "
       "`cd environments/${branch}` and `terraform apply -auto-approve`. Cloud Build substitutes `$_REF`, the `ref` of "
       "the webhook body, into the script text before the shell runs, so a ref containing `$(...)` is executed as a "
       "command even inside double quotes; `basename` also turns `refs/heads/feature/prod` into `prod`, so a push to "
       "`feature/prod` reaches `terraform apply -auto-approve` for the `prod` environment. The steps instead pass the "
       "value with `env: ['REF=$_REF']`, read it as the quoted shell variable `$${REF}`, and use `environments/dev` or "
       "`environments/prod` only when the ref is exactly `refs/heads/dev` or `refs/heads/prod`; other refs plan every "
       "environment and skip apply, as the source intends. Shell variables (`$${branch}`, `$${dir}`, `$${env}`) are "
       "written with `$$`, which the substitution page defines as a literal `$`, and paths are quoted.\n")
k = s.index(anchor)
s = s[:k] + add + s[k:]
open(p, 'w').write(s)
