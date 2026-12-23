# hooks

| Name | Description | Path |
|------|-------------|------|
| useConnection | Returns the current connection state during an active connection… | [useConnection.md](./useConnection.md) |
| useConnectionStore | Subscribes to the connection store (connection state) (v13). | [useConnectionStore.md](./useConnectionStore.md) |
| useEdge | Returns the edge with the given ID; re-renders only when that edge changes (v13). | [useEdge.md](./useEdge.md) |
| useEdges | Returns an array of all current edges in the flow; re-renders… | [useEdges.md](./useEdges.md) |
| useEdgesData | Subscribes to the `data` of one or more edges (v13.1). | [useEdgesData.md](./useEdgesData.md) |
| useEdgesState | Controlled フローのプロトタイプ作成を容易にするフック。エッジの状態を… | [useEdgesState.md](./useEdgesState.md) |
| useEdgesStore | Subscribes to the edges store (edges, edgeLookup, connectionLookup) (v13). | [useEdgesStore.md](./useEdgesStore.md) |
| useEqualSelector | Wraps a selector with a custom equality check for the store hooks (v13). | [useEqualSelector.md](./useEqualSelector.md) |
| useHandleConnections | Removed in v13: use useNodeConnections() (page documents v12 and earlier). | [useHandleConnections.md](./useHandleConnections.md) |
| useInternalNode | 指定した ID のノードの内部表現を返す。ノードに変化があるたびに再… | [useInternalNode.md](./useInternalNode.md) |
| useInternalNodes | Returns the internal node objects for the given node IDs (v13). | [useInternalNodes.md](./useInternalNodes.md) |
| useKeyPress | 指定したキーコードが現在押下されているかどうかを返すフック。 | [useKeyPress.md](./useKeyPress.md) |
| useNode | Returns the node with the given ID; re-renders only when that node changes (v13). | [useNode.md](./useNode.md) |
| useNodeConnections | 特定のノードへの接続の配列を返す。ハンドルタイプや ID でフィルタリング… | [useNodeConnections.md](./useNodeConnections.md) |
| useNodeId | このフックを使用しているコンポーネントが属するノードの ID を返す。 | [useNodeId.md](./useNodeId.md) |
| useNodes | フロー内の全ノードの配列を返す。選択・移動を含むあらゆるノード変化で… | [useNodes.md](./useNodes.md) |
| useNodesData | 指定したノードの `data` オブジェクトの変化を購読する。 | [useNodesData.md](./useNodesData.md) |
| useNodesInitialized | フロー内の全ノードが測定され、幅と高さが割り当てられているかどうかを… | [useNodesInitialized.md](./useNodesInitialized.md) |
| useNodesState | Controlled フローのプロトタイプ作成を容易にするフック。ノードの状態を… | [useNodesState.md](./useNodesState.md) |
| useNodesStore | Subscribes to the nodes store (nodes, nodeLookup, parentLookup) (v13). | [useNodesStore.md](./useNodesStore.md) |
| useOnSelectionChange | React Flow グラフ内のノード・エッジの選択変化を監視する… | [useOnSelectionChange.md](./useOnSelectionChange.md) |
| useOnViewportChange | パン・ズームなどのビューポート変化に対して開始・変化中・終了の各… | [useOnViewportChange.md](./useOnViewportChange.md) |
| useOptionsStore | Subscribes to the options store (ReactFlowState settings and actions) (v13). | [useOptionsStore.md](./useOptionsStore.md) |
| useReactFlow | ノード・エッジの操作やビューポート制御、フロー状態の照会が可能な… | [useReactFlow.md](./useReactFlow.md) |
| useReactFlowStoreApi | Returns the store APIs of the six stores for on-demand reads (v13, replaces useStoreApi). | [useReactFlowStoreApi.md](./useReactFlowStoreApi.md) |
| useSelectionStore | Subscribes to the selection store (userSelectionRect) (v13). | [useSelectionStore.md](./useSelectionStore.md) |
| useStore | Removed in v13: replaced by use...Store hooks such as useNodesStore (page documents v12 and earlier). | [useStore.md](./useStore.md) |
| useStoreApi | Renamed in v13: now useReactFlowStoreApi (page documents v12 and earlier). | [useStoreApi.md](./useStoreApi.md) |
| useUpdateNodeInternals | ノードのハンドルをプログラムで変更した際に React Flow の内部… | [useUpdateNodeInternals.md](./useUpdateNodeInternals.md) |
| useViewport | コンポーネント内でビューポートの現在状態を読み取るための便利なフック。 | [useViewport.md](./useViewport.md) |
| useViewportStore | Subscribes to the viewport store (transform, width, height) (v13). | [useViewportStore.md](./useViewportStore.md) |
