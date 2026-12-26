from collections import OrderedDict
list_xsuffix=['logx_-InfTo-4.5','logx_-4.5To-3.5','logx_-3.5To0']
list_xsuffix_b=[ '__b'+s1 for s1 in list_xsuffix]
list_xsuffix_bbar=[ '__bbar'+s1 for s1 in list_xsuffix]
list_xsuffix_bb=[ '__b'+s1+"__b"+s2 for s1 in list_xsuffix for s2 in list_xsuffix]
list_xsuffix_bbbar=[ '__b'+s1+'__bbar'+s2 for s1 in list_xsuffix for s2 in list_xsuffix]
list_xsuffix_bbarbbar=[ '__bbar'+s1+"__bbar"+s2 for s1 in list_xsuffix for s2 in list_xsuffix]

dict_bsuffix_to_xsuffix={
    '_b':list_xsuffix_b,
    '_bbar':list_xsuffix_bbar,
    '_bb':list_xsuffix_bb,
    '_bbbar':list_xsuffix_bbbar,
    '_bbarbbar':list_xsuffix_bbarbbar,
}


subprocnames={
    'OtherBkg':['VV','WJets_MG'],
    'QCD_bEnriched':['QCD_bEnriched'],
    'SingleTop_sch_top':['SingleTop_sch_Lep'],
    'SingleTop_tch_top':['SingleTop_tch_top_Incl'],
    'SingleTop_tch_antitop':['SingleTop_tch_antitop_Incl'],
    'SingleTop_tW':['SingleTop_tW_antitop_NoFullyHad','SingleTop_tW_top_NoFullyHad'],
    'TTLL':['TTLL_powheg'],
    'TTLJ':['TTLJ_powheg'],
    'DY':['DY']
}

dict_proc=OrderedDict()
dict_proc['Data']={
    "procs":["Data"],
    "name":"Data",
    "IsData":True,
    "color":1,
}
for proc in subprocnames:
    subprocs=subprocnames[proc]
    dict_proc[proc]={'procs':[]}
    ##---Not a b-induced event
    for subproc in subprocs:

        dict_proc[proc]['procs'].append(subproc+"_") ## not a b incuded event
        dict_proc[proc]['color']=8
                
    
    ##---b-induced event
    for bsuffix in dict_bsuffix_to_xsuffix:
        ##bsuffix=_b
        xsuffixs=dict_bsuffix_to_xsuffix[bsuffix]
        for xsuffix in xsuffixs:
            #VV_bbbar___blogx_-InfTo-4.5__bbarlogx_-3.5To0
            this_procname=f"{proc}{bsuffix}_{xsuffix}"
            if not this_procname in dict_proc :
                dict_proc[this_procname]={}
            if not 'procs' in dict_proc[this_procname]:
                dict_proc[this_procname]['procs']=[]
                dict_proc[this_procname]['color']=8
                dict_proc[this_procname]['name']=this_procname
            if proc=='DY':
                dict_proc[this_procname]['IsSig']=True
            for subproc in subprocs:
                ##subproc='VV'
                this_subprocname=f"{subproc}{bsuffix}_{xsuffix}"
                dict_proc[this_procname]['procs'].append(this_subprocname) ## not a b incuded event 
        
                
f=open('proc_bbbar_bsuffixall_xsuffix_dc.py','w')
f.write('([\n')
for proc in dict_proc:
    #f.write(f'dict_proc[{proc}]=' + str(dict_proc[proc]))
    f.write(f'("{proc}",'+str(dict_proc[proc])+'), \n'   )
f.write('])')
f.close()
