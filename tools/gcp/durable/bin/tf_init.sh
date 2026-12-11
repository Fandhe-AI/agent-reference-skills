case "${REF}" in
  refs/heads/dev|refs/heads/prod)
    cd "environments/${REF#refs/heads/}"
    terraform init
    ;;
  *)
    for dir in environments/*/
    do
      cd "${dir}"
      env=${dir%*/}
      env=${env#*/}
      echo ""
      echo "*************** TERRAFORM INIT ******************"
      echo "******* At environment: ${env} ********"
      echo "*************************************************"
      terraform init || exit 1
      cd ../../
    done
    ;;
esac
