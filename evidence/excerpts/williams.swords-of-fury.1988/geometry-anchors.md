# Exact retained geometry anchors

Table SHA-256: 68943b235efdbca5b51182bd6cf8c5cb326d90cdf511953cc7bf25b14dad4b0f. Embedded script: 719ed65888f146764f9490baea54f55d2acd210fbe807943823f2df89bacc717. Official extraction manifest: 3e32ff2f144b35b0795cfa0d5b84b84f817c5a8b0d58428af4fc128f9baba29a; 1894 files, 196452946 bytes. Bounds: left 0, top 0, right 952.9412, bottom 1976.471. Extraction: vpxtool git:v0.33.3. Transformation: repository extract_spatial_candidates, normalized x=(x-left)/(right-left), y=(y-top)/(bottom-top), rounded to six decimals; wall coordinates are vertex centroids. Player view: x left 0/right 1, y rear 0/apron 1.

Coordinates below reproduce the retained model. Observed fixture anchors do not locate internal contacts or windings. Candidate insert-light anchors are render geometry, not observed physical bulb sockets. GI and flasher effects are excluded from physical socket placement. The status column is the state of the coordinate when it was extracted; the definition states what later checks confirmed or replaced.

| binding | placement/object | role | x | y | status |
| --- | --- | --- | --- | --- | --- |
| pinmame.input.switch:10 | switch-10.drain | sensor | 0.475465 | 0.977126 | observed |
| pinmame.input.switch:11 | switch-11.slot1 | sensor | 0.838225 | 0.870575 | observed |
| pinmame.input.switch:12 | switch-12.slot2 | sensor | 0.768382 | 0.891109 | observed |
| pinmame.input.switch:13 | switch-13.slot3 | sensor | 0.69655 | 0.912425 | observed |
| pinmame.input.switch:14 | switch-14.sw14 | sensor | 0.938309 | 0.87763 | observed |
| pinmame.input.switch:15 | switch-15.sw15 | sensor | 0.86858 | 0.135003 | observed |
| pinmame.input.switch:16 | switch-16.sw16 | sensor | 0.865942 | 0.246748 | observed |
| pinmame.input.switch:17 | switch-17.sw17 | sensor | 0.091368 | 0.052456 | observed |
| pinmame.input.switch:18 | switch-18.sw18 | sensor | 0.149968 | 0.059116 | observed |
| pinmame.input.switch:19 | switch-19.sw19 | sensor | 0.20729 | 0.065983 | observed |
| pinmame.input.switch:20 | switch-20.sw20 | sensor | 0.265427 | 0.072423 | observed |
| pinmame.input.switch:21 | switch-21.sw21 | sensor | 0.32323 | 0.07903 | observed |
| pinmame.input.switch:23 | switch-23.sw23 | sensor | 0.216684 | 0.490579 | observed |
| pinmame.input.switch:24 | switch-24.sw24 | sensor | 0.316181 | 0.469969 | observed |
| pinmame.input.switch:25 | switch-25.sw25 | sensor | 0.128409 | 0.714109 | observed |
| pinmame.input.switch:26 | switch-26.tsw26 | sensor | 0.298715 | 0.288654 | observed |
| pinmame.input.switch:27 | switch-27.tsw27 | sensor | 0.317893 | 0.251469 | observed |
| pinmame.input.switch:28 | switch-28.tsw28 | sensor | 0.671005 | 0.232754 | observed |
| pinmame.input.switch:29 | switch-29.tsw29 | sensor | 0.695081 | 0.268604 | observed |
| pinmame.input.switch:30 | switch-30.tsw30 | sensor | 0.719648 | 0.303902 | observed |
| pinmame.input.switch:31 | switch-31.tsw31 | sensor | 0.853185 | 0.480259 | observed |
| pinmame.input.switch:32 | switch-32.tsw32 | sensor | 0.869271 | 0.513109 | observed |
| pinmame.input.switch:37 | switch-37.sw37 | sensor | 0.0 | 0.0 | observed |
| pinmame.input.switch:38 | switch-38.sw38 | sensor | 0.776942 | 0.42509 | observed |
| pinmame.input.switch:39 | switch-39.sw39 | sensor | 0.114239 | 0.527536 | observed |
| pinmame.input.switch:40 | switch-40.sw40 | sensor | 0.0 | 0.0 | observed |
| pinmame.input.switch:46 | switch-46.sw46 | sensor | 0.496077 | 0.065468 | observed |
| pinmame.input.switch:47 | switch-47.sw47 | sensor | 0.821212 | 0.008455 | observed |
| pinmame.input.switch:48 | switch-48.sw48 | sensor | 0.776728 | 0.713819 | observed |
| pinmame.input.switch:54 | switch-54.sw54 | sensor | 0.062129 | 0.165818 | observed |
| pinmame.input.switch:55 | switch-55.sw55 | sensor | 0.136826 | 0.404371 | observed |
| pinmame.input.switch:56 | switch-56.sw56 | sensor | 0.137057 | 0.383649 | observed |
| pinmame.input.switch:57 | switch-57.sw57 | sensor | 0.056278 | 0.786747 | observed |
| pinmame.input.switch:59 | switch-59.sw59 | sensor | 0.846704 | 0.749111 | observed |
| pinmame.input.switch:63 | switch-63.leftslingshot | sensor | 0.222914 | 0.703892 | observed |
| pinmame.input.switch:64 | switch-64.rightslingshot | sensor | 0.683598 | 0.701201 | observed |
| pinmame.output.solenoid:1 | solenoid-1.drain | effect | 0.475465 | 0.977126 | observed |
| pinmame.output.solenoid:2 | solenoid-2.slot1 | effect | 0.838225 | 0.870575 | observed |
| pinmame.output.solenoid:4 | solenoid-4.sw54 | effect | 0.062129 | 0.165818 | observed |
| pinmame.output.solenoid:5 | solenoid-5.sw18 | effect | 0.149968 | 0.059116 | observed |
| pinmame.output.solenoid:6 | solenoid-6.sw55 | effect | 0.136826 | 0.404371 | observed |
| pinmame.output.solenoid:8 | solenoid-8.sw19 | effect | 0.20729 | 0.065983 | observed |
| pinmame.output.solenoid:14 | solenoid-14.sw57 | effect | 0.056278 | 0.786747 | observed |
| pinmame.output.solenoid:15 | solenoid-15.sw17 | effect | 0.091368 | 0.052456 | observed |
| pinmame.output.solenoid:17 | solenoid-17.bottomgate | effect | 0.965186 | 0.264646 | observed |
| pinmame.output.solenoid:18 | solenoid-18.leftslingshot | effect | 0.222914 | 0.703892 | observed |
| pinmame.output.solenoid:19 | solenoid-19.topgate | effect | 0.969845 | 0.153462 | observed |
| pinmame.output.solenoid:20 | solenoid-20.rightslingshot | effect | 0.683598 | 0.701201 | observed |
| pinmame.output.solenoid:21 | solenoid-21.sw20 | effect | 0.265427 | 0.072423 | observed |
| pinmame.output.solenoid:22 | solenoid-22.sw21 | effect | 0.32323 | 0.07903 | observed |
| pinmame.output.lamp:1 | lamp-1.l1 | emitter | 0.346988 | 0.71185 | candidate |
| pinmame.output.lamp:2 | lamp-2.l2 | emitter | 0.400129 | 0.707557 | candidate |
| pinmame.output.lamp:3 | lamp-3.l3 | emitter | 0.454419 | 0.707419 | candidate |
| pinmame.output.lamp:4 | lamp-4.l4 | emitter | 0.505836 | 0.70825 | candidate |
| pinmame.output.lamp:5 | lamp-5.l5 | emitter | 0.558115 | 0.712958 | candidate |
| pinmame.output.lamp:6 | lamp-6.l6 | emitter | 0.505919 | 0.333218 | candidate |
| pinmame.output.lamp:7 | lamp-7.l7 | emitter | 0.505643 | 0.372303 | candidate |
| pinmame.output.lamp:9 | lamp-9.l9 | emitter | 0.066966 | 0.64539 | candidate |
| pinmame.output.lamp:10 | lamp-10.l10 | emitter | 0.101872 | 0.614086 | candidate |
| pinmame.output.lamp:11 | lamp-11.l11 | emitter | 0.847886 | 0.707629 | candidate |
| pinmame.output.lamp:12 | lamp-12.l12 | emitter | 0.847526 | 0.678028 | candidate |
| pinmame.output.lamp:13 | lamp-13.l13 | emitter | 0.375713 | 0.663931 | candidate |
| pinmame.output.lamp:14 | lamp-14.l14 | emitter | 0.452695 | 0.66407 | candidate |
| pinmame.output.lamp:15 | lamp-15.l15 | emitter | 0.526231 | 0.663931 | candidate |
| pinmame.output.lamp:16 | lamp-16.l16 | emitter | 0.453844 | 0.624738 | candidate |
| pinmame.output.lamp:22 | lamp-22.l22 | emitter | 0.45245 | 0.820466 | candidate |
| pinmame.output.lamp:23 | lamp-23.l23 | emitter | 0.234277 | 0.513257 | candidate |
| pinmame.output.lamp:24 | lamp-24.l24 | emitter | 0.335101 | 0.491028 | candidate |
| pinmame.output.lamp:26 | lamp-26.l26 | emitter | 0.360912 | 0.295333 | candidate |
| pinmame.output.lamp:27 | lamp-27.l27 | emitter | 0.380198 | 0.258482 | candidate |
| pinmame.output.lamp:28 | lamp-28.l28 | emitter | 0.606638 | 0.244017 | candidate |
| pinmame.output.lamp:29 | lamp-29.l29 | emitter | 0.632353 | 0.278802 | candidate |
| pinmame.output.lamp:30 | lamp-30.l30 | emitter | 0.657354 | 0.313587 | candidate |
| pinmame.output.lamp:31 | lamp-31.l31 | emitter | 0.785486 | 0.495166 | candidate |
| pinmame.output.lamp:32 | lamp-32.l32 | emitter | 0.78466 | 0.526018 | candidate |
| pinmame.output.lamp:33 | lamp-33.l33 | emitter | 0.343453 | 0.756297 | candidate |
| pinmame.output.lamp:34 | lamp-34.l34 | emitter | 0.411914 | 0.737029 | candidate |
| pinmame.output.lamp:35 | lamp-35.l35 | emitter | 0.492494 | 0.737345 | candidate |
| pinmame.output.lamp:36 | lamp-36.l36 | emitter | 0.560955 | 0.756455 | candidate |
| pinmame.output.lamp:38 | lamp-38.l38 | emitter | 0.756828 | 0.612455 | candidate |
| pinmame.output.lamp:39 | lamp-39.l39 | emitter | 0.758594 | 0.575684 | candidate |
| pinmame.output.lamp:40 | lamp-40.l40 | emitter | 0.507347 | 0.225075 | candidate |
| pinmame.output.lamp:41 | lamp-41.l41 | emitter | 0.449487 | 0.267781 | candidate |
| pinmame.output.lamp:42 | lamp-42.l42 | emitter | 0.561397 | 0.267896 | candidate |
| pinmame.output.lamp:43 | lamp-43.l43 | emitter | 0.121268 | 0.534826 | candidate |
| pinmame.output.lamp:44 | lamp-44.l44 | emitter | 0.148809 | 0.557808 | candidate |
| pinmame.output.lamp:45 | lamp-45.l45 | emitter | 0.178469 | 0.579769 | candidate |
| pinmame.output.lamp:49 | lamp-49.l49 | emitter | 0.055519 | 0.730424 | candidate |
| pinmame.output.lamp:50 | lamp-50.l50 | emitter | 0.062063 | 0.388625 | candidate |
| pinmame.output.lamp:51 | lamp-51.l51 | emitter | 0.477108 | 0.299581 | candidate |
| pinmame.output.lamp:52 | lamp-52.l52 | emitter | 0.536158 | 0.299811 | candidate |
| pinmame.output.lamp:53 | lamp-53.l53 | emitter | 0.414898 | 0.187886 | candidate |
| pinmame.output.lamp:54 | lamp-54.l54 | emitter | 0.592232 | 0.194202 | candidate |
| pinmame.output.lamp:55 | lamp-55.l55 | emitter | 0.37258 | 0.183514 | candidate |
| pinmame.output.lamp:56 | lamp-56.l56 | emitter | 0.632535 | 0.196631 | candidate |

The script-controlled GI collection is GI001 through GI015. GI016..018 exist outside the collection. Neither membership nor a glow object proves a factory bulb/socket inventory.

## Objects read later

| Object | x | y | Used for |
| --- | --- | --- | --- |
| trigger sw61 | 0.625254 | 0.178556 | switch 62, at the right leg of the top loop |
| trigger sw62 | 0.40636 | 0.178556 | switch 61, at the left leg |
| primitive droplamp1, centre of its mesh | 0.088713 | 0.055922 | lamp 17 |
| primitive droplamp2, centre of its mesh | 0.147186 | 0.062634 | lamp 18 |
| primitive droplamp3, centre of its mesh | 0.208229 | 0.06964 | lamp 19 |
| primitive droplamp4, centre of its mesh | 0.26906 | 0.076623 | lamp 20 |
| primitive droplamp5, centre of its mesh | 0.325972 | 0.083153 | lamp 21 |
| primitive ramplamp001, centre of its mesh | 0.866935 | 0.11662 | lamp 46 |
| primitive ramplamp002, centre of its mesh | 0.866586 | 0.22586 | lamp 47 |
| primitive ramplamp003, centre of its mesh | 0.866634 | 0.322344 | lamp 48 |
| light GI_016 | 0.035112 | 0.086889 | solenoid 10, mini-playfield bulb |
| light GI_017 | 0.045206 | 0.201442 | solenoid 10, mini-playfield bulb |
| light GI_018 | 0.051417 | 0.229519 | solenoid 10, mini-playfield bulb |
| baked light picture of output 9, brightest point | 0.546 | 0.062 | check of solenoid 9 |
| baked light picture of output 32, brightest point | 0.939 | 0.373 | solenoid 32 |

The script drives light l38 with lamp 38 and l39 with lamp 39, but the playfield's lettering and the factory drawing put 3X (38) at
l39 and 2X (39) at l38. Triggers sw61 and sw62 are crossed in the same way. sw37 and sw40 are meshes with their origin at the table's
corner, so their rows above hold no position.
