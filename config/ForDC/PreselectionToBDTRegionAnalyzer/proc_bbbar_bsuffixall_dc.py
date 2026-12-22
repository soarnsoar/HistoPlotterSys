([ ##---OtherBkg
    (p+s, {
        "procs": [subp+s for subp in ['VV','WJets_MG']],
        "color": 8,
        "name": p+s,
    })
    for p in ['OtherBkg']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]
 

    
+[ ##---QCD
    (p+s, {
        "procs": [subp+s for subp in ['QCD_bEnriched']],
        "color": 8,
        "name": p+s,
    })
    for p in ['QCD_bEnriched']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]   


+[ ##---ST sch top
    (p+s, {
        "procs": [subp+s for subp in ['SingleTop_sch_Lep']],
        "color": 8,
        "name": p+s,
    })
    for p in ['SingleTop_sch_top']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]


+[ ##---ST tch top
    (p+s, {
        "procs": [subp+s for subp in ['SingleTop_tch_top_Incl']],
        "color": 8,
        "name": p+s,
    })
    for p in ['SingleTop_tch_top']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]


+[ ##---ST tch antitop
    (p+s, {
        "procs": [subp+s for subp in ['SingleTop_tch_antitop_Incl']],
        "color": 8,
        "name": p+s,
    })
    for p in ['SingleTop_tch_antitop']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]


+[ ##---ST_tW
    (p+s, {
        "procs": [subp+s for subp in ["SingleTop_tW_antitop_NoFullyHad","SingleTop_tW_top_NoFullyHad"]],
        "color": 8,
        "name": p+s,
    })
    for p in ['SingleTop_tW']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]


+[ ##---TTLL
    (p+s, {
        "procs": [subp+s for subp in ['TTLL_powheg']],
        "color": 8,
        "name": p+s,
    })
    for p in ['TTLL']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
    ]


+[ ##---TTLJ
    (p+s, {
        "procs": [subp+s for subp in ['TTLJ_powheg']],
        "color": 8,
        "name": p+s,
    })
    for p in ['TTLJ']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
]

+[ ##---DY
    (p+s, {
        "procs": [subp+s for subp in ['DY']],
        "color": 8,
        "name": p+s,
        "IsSig": True
    })
    for p in ['DY']
    for s in ["_b", "_bbar", "_bb", "_bbarbbar", "_bbbar",""]
    ]

+[        
    ("Data",{
        "procs":["Data"],
        "name":"Data",
        "IsData":True,
        "color":1,
    }),
])
