case "${REF}" in
  refs/heads/dev|refs/heads/prod)
    cd "environments/${REF#refs/heads/}"
    terraform apply -auto-approve
    ;;
  *)
    echo "***************************** SKIPPING APPLYING *******************************"
    echo "Ref '${REF}' does not represent an official environment."
    echo "*******************************************************************************"
    ;;
esac
