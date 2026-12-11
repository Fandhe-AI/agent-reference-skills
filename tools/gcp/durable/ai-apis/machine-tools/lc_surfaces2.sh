#!/bin/bash
# lifecycle.json の機能単位の告知に名前が出る面が、生成ページのどこに現れるかを数える（候補の一覧。読み取り専用。区切りは ;; ）
O=<REPO_ROOT>/_/tools/gcp/out
while IFS= read -r line; do
  label=${line%%;;*}; rest=${line#*;;}; pat=${rest%%;;*}; dirs=${rest#*;;}
  read -r -a DS <<< "$dirs"; P=(); for d in "${DS[@]}"; do P+=("$O/$d"); done
  echo "## $label  [$pat]  files=$(grep -rlE "$pat" "${P[@]}" | wc -l | tr -d ' ') hits=$(grep -rhoE "$pat" "${P[@]}" | wc -l | tr -d ' ')"
  grep -rhoE "\`[A-Za-z0-9._]*($pat)[A-Za-z0-9._]*\`" "${P[@]}" | sort | uniq -c | sort -rn | head -8
done <<'L'
dialogflow Article suggestion / FAQ assist / Smart compose;;articleSuggestion|ARTICLE_SUGGESTION|faqAssist|FAQ|smartCompose|SMART_COMPOSE;;gcp-dialogflow/references
documentai HITL / human review;;humanReview|HumanReview|reviewDocument|HITL;;gcp-ai-apis/references/rest/documentai gcp-ai-apis/references/rest-schemas/documentai gcp-ai-apis/references/iam
dlp Data Catalog actions;;publishFindingsToCloudDataCatalog|PublishFindingsToCloudDataCatalog|TagResources|tagResources;;gcp-sdp-fraud-defense/references
vision emotion likelihood / celebrity;;joyLikelihood|sorrowLikelihood|angerLikelihood|surpriseLikelihood|[Cc]elebrit;;gcp-ai-apis/references/rest/vision gcp-ai-apis/references/rest-schemas/vision gcp-ai-apis/references/gcloud
videointelligence celebrity;;[Cc]elebrit;;gcp-ai-apis/references/rest/videointelligence gcp-ai-apis/references/rest-schemas/videointelligence
jobs v3 / v3p1beta1 (Lifecycle Notes);;Lifecycle \(the `v3`;;gcp-ai-apis/references/rest/jobs gcp-ai-apis/references/rest-schemas/jobs
L
