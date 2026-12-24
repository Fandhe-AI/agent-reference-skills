# gcp-networking: ディレクトリ構成

SKILL.md から分けた節。内容は元のまま（ツリーに layout.md の行だけを足した）。相対リンクは SKILL.md と同じ階層を基準にしている。

## ディレクトリ構成

```text
skills/gcp-networking/
  SKILL.md
  layout.md                       # このディレクトリツリー（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
      README.md
      dns/
        README.md                 # gcloud dns（Cloud DNS: managed-zones・record-sets・policies・response-policies・dns-keys・outbound-endpoints）
        dns-<group>.md
      edge-cache/
        README.md                 # gcloud edge-cache（Media CDN: keysets / origins / services / operations）
        edge-cache-<group>.md
      edge-cloud/
        README.md                 # gcloud edge-cloud（Google Distributed Cloud connected: container clusters / networking / api-keys / identity-providers 等）
        edge-cloud-<group>.md
      ids/
        README.md                 # gcloud ids（Cloud IDS: endpoints・operations）
      network-connectivity/
        README.md                 # gcloud network-connectivity（hubs・spokes・internal-ranges・policy-based-routes・regional-endpoints・service-connection-policies 等）
      network-management/
        README.md                 # gcloud network-management（connectivity-tests・vpc-flow-logs-configs・network-monitoring-providers）
      network-security/
        README.md                 # gcloud network-security（firewall endpoints・security profiles・address groups・intercept / mirroring・gateway-security-policies・TLS policies 等）
        network-security-<group>.md
      network-services/
        README.md                 # gcloud network-services（meshes・gateways・http / grpc / tcp / tls routes・service-lb-policies・service-bindings・endpoint-policies・multicast 等）
        network-services-<group>.md
      number-registry/
        README.md                 # gcloud number-registry（alpha のみ）
      service-directory/
        README.md                 # gcloud service-directory
      service-extensions/
        README.md                 # gcloud service-extensions（wasm-plugins・lb-traffic-extensions・lb-route-extensions・lb-edge-extensions・authz-extensions 等）
        service-extensions-<group>.md
      zone-management/
        README.md                 # gcloud zone-management（alpha のみ）
        zone-management-<group>.md  # GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS
    iam/                          # 機械生成: IAM roles-permissions reference、取得日は各ページの Notes
      README.md
      <service>.md                # apim / dns / edgecontainer / edgenetwork / firewallinsights / ids / networkactions（Service Extensions）/ networkconnectivity-1・2 / networkmanagement / networksecurity-1・2 / networkservices-1・2 / servicedirectory / vpcaccess / cloudnumberregistry / serviceextensions
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # apim / dns / ids / networkconnectivity / networkmanagement / networksecurity / networkservices / servicedirectory / trafficdirector / vpcaccess
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # rest/ と同じ 10 API
        <api>.md
    vpc-overview/                 # 公式ガイド由来（手書き）: VPC の概要・VPC ネットワーク・サブネット・IPv6・MTU・network profiles・クォータ・legacy network
      README.md
      <page>.md                   # 例: overview.md / vpc.md / subnets.md
    vpc-routes/                   # ルートの種類・静的ルート・policy-based routes・ルートの操作
      README.md
      <page>.md
    vpc-ip-addresses/             # IP アドレスの種類・静的内部 IP・alias IP・BYOIP・内部レンジ・外部 IP の移動・Network Service Tiers
      README.md
      <page>.md
    vpc-peering-shared-vpc/       # VPC Network Peering（接続の仕様・設定）・Shared VPC
      README.md
      <page>.md
    firewall-policies/            # firewall policies の概要・VPC firewall rules・階層 / グローバルポリシー・ルール構成要素・評価順序
      README.md
      <page>.md
    cloud-ngfw/                   # Cloud NGFW: ティア・タグ・アドレスグループ・FQDN・firewall endpoints・security profiles・IPS・TLS inspection・URL filtering
      README.md
      <page>.md
    cloud-dns/                    # Cloud DNS: ゾーン・レコード・policies（server / response / routing）・DNSSEC・ハイブリッド DNS のベストプラクティス・クォータ
      README.md
      <page>.md
    cloud-nat/                    # Cloud NAT: Public NAT・Private NAT・IP とポート・NAT rules・他製品との相互作用・クォータ
      README.md
      <page>.md
    cloud-router/                 # Cloud Router: BGP の動作・学習 / アドバタイズルート・BGP route policies・作成・クォータ
      README.md
      <page>.md
    cloud-vpn/                    # Cloud VPN: HA VPN のトポロジー・ネットワークとルーティングの選択・IKE 暗号・ピアゲートウェイ・クォータ・Classic VPN の BGP 非推奨
      README.md
      <page>.md                   # 例: classic-vpn-deprecation.md
    cloud-interconnect/           # Cloud Interconnect: 種類・用語・Dedicated / Partner / Cross-Cloud・ベストプラクティス・クォータ
      README.md
      <page>.md
    network-connectivity-center/  # Network Connectivity Center: 製品の選び方・hub と spoke・VPC spokes・トポロジー・spoke フィルター・router appliance・NCC Gateway・クォータ
      README.md
      <page>.md
    private-service-connect/      # Private Service Connect: endpoint・published services・network attachments・アーキテクチャ・設定
      README.md
      <page>.md
    private-access/               # プライベートアクセスの選択肢・Private Google Access・private services access・Serverless VPC Access
      README.md
      <page>.md
    network-intelligence-center/  # Network Intelligence Center の各モジュール（Connectivity Tests・Network Topology・Performance Dashboard・Firewall Insights・Network Analyzer・Flow Analyzer・Cloud Network Insights）・VPC Flow Logs
      README.md
      <page>.md                   # 例: cloud-network-insights-overview.md
    network-security-integration-ids/  # Network Security Integration（in-band / out-of-band・security profiles）・Cloud IDS
      README.md
      <page>.md
    secure-web-proxy/             # Secure Web Proxy: ポリシーとルール・explicit proxy / next hop のデプロイ・TLS inspection・UrlList / CEL リファレンス・クォータ
      README.md
      <page>.md
    service-directory/            # Service Directory: 概要・用語・namespace / service / endpoint の設定・クォータ
      README.md
      <page>.md
    traffic-director/             # Cloud Service Mesh のサービスルーティング（Traffic Director API）: proxyless gRPC・Envoy・Mesh / HTTPRoute / GRPCRoute / TCPRoute・xDS・高度なトラフィック管理
      README.md
      <page>.md                   # 例: proxyless-overview.md / xds-control-plane-apis.md
    gdc-connected/                # Google Distributed Cloud connected: 概要・ネットワーク機能・networks / subnetworks / clusters・クォータ
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（12）: `dns` / `edge-cache`（Media CDN）/ `edge-cloud` / `ids` / `network-connectivity` / `network-management` / `network-security` / `network-services` / `number-registry` / `service-directory` / `service-extensions` / `zone-management`。`number-registry` と `zone-management` は README 上 alpha コマンドのみ。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）（各ページ冒頭に明記）。

`references/rest/` `references/rest-schemas/` の API（10）: `apim`（API Management API。README の説明は既存インフラの shadow API の検出）/ `dns` / `ids` / `networkconnectivity` / `networkmanagement` / `networksecurity` / `networkservices` / `servicedirectory` / `trafficdirector`（Traffic Director API）/ `vpcaccess`（Serverless VPC Access API。README の説明は VPC access connector の管理）。

`references/iam/` のサービス: `apim` / `dns` / `edgecontainer`（Distributed Cloud Edge Container）/ `edgenetwork`（Distributed Cloud Edge Network）/ `firewallinsights` / `ids` / `networkactions`（Service Extensions）/ `networkconnectivity`（2 分割）/ `networkmanagement` / `networksecurity`（2 分割）/ `networkservices`（2 分割）/ `servicedirectory` / `vpcaccess` / `cloudnumberregistry` / `serviceextensions`。
