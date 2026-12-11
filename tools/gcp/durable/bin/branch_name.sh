branch="${REF#refs/heads/}"
git checkout "${branch}"
echo "***********************"
git branch --show-current
echo "***********************"
