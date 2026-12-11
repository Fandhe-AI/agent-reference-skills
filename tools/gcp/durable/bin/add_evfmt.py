"""gen_machine.py の REST_ERRATA に eventarc スキーマ説明のリソース名書式の誤記 3 件の訂正を足す（1 回だけ実行）。"""
import sys

p = sys.argv[1]
t = open(p).read()
anchor = "    ('eventarc', 'preview the review, but do not post it',\n"
assert t.count(anchor) == 1
assert 'messagesBuses' not in t

PFX = 'Corrected from the official docs (the Discovery text above is verbatim): '
ROWS = (
    ('projects/{project}/location/{location}/channels/{channel_id}',
     PFX + 'the `ChannelConnection.channel` description gives the format `projects/{project}/location/{location}/channels/{channel_id}`; '
     'the collection is `locations` (plural): the eventarc.v1 Discovery path pattern for channels is `projects/[^/]+/locations/[^/]+/channels/[^/]+`, '
     'so the value has the form `projects/{project}/locations/{location}/channels/{channel_id}`'),
    ('messagesBuses/{MESSAGE_BUS_ID)',
     PFX + 'the `GoogleApiSource.destination` description gives the format `projects/{PROJECT_ID}/locations/{region}/messagesBuses/{MESSAGE_BUS_ID)`; '
     'the collection is `messageBuses` (the eventarc.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/messageBuses/[^/]+`) and the closing brace is `}`, '
     'so the value has the form `projects/{PROJECT_ID}/locations/{region}/messageBuses/{MESSAGE_BUS_ID}`'),
    ('Format: `projects/{project}/locations/{location}/topics/{topic}`',
     PFX + 'the `GoogleCloudEventarcV1PipelineDestination.topic` description gives the format `projects/{project}/locations/{location}/topics/{topic}`; '
     'a Pub/Sub topic name has no location segment: the pubsub.v1 Discovery path pattern is `projects/[^/]+/topics/[^/]+`, the `Channel.pubsubTopic` '
     'description in the same document gives `projects/{project}/topics/{topic_id}`, and `gcloud eventarc pipelines create --destinations=pubsub_topic=...` '
     '(gcloud 593.0.0, `googlecloudsdk/api_lib/eventarc/pipelines.py`) builds `projects/{project}/topics/{topic}`. '
     'The value has the form `projects/{project}/topics/{topic}`'),
)
lines = ["    # eventarc スキーマ説明のリソース名書式の誤記（location 単数形・messagesBuses・Pub/Sub topic への locations 混入）\n"]
for m, note in ROWS:
    lines.append(f"    ('eventarc', {m!r},\n     {note!r}),\n")
open(p, 'w').write(t.replace(anchor, ''.join(lines) + anchor, 1))
print('ok')
