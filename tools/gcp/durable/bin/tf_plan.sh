case "${REF}" in
  refs/heads/dev|refs/heads/prod)
    cd "environments/${REF#refs/heads/}"
    terraform plan
    ;;
  *)
    for dir in environments/*/
    do
      cd "${dir}"
      env=${dir%*/}
      env=${env#*/}
      echo ""
      echo "*************** TERRAFOM PLAN ******************"
      echo "******* At environment: ${env} ********"
      echo "*************************************************"
      terraform plan || exit 1
      cd ../../
    done
    ;;
esac
