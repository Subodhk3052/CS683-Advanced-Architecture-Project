COMMON_JOB_ARGS = '--warmup_instructions=0 --simulation_instructions=250000000'

cloudsuite_hom = [
    dict(
        name='cassandra_phase0_core0',
        bench_args='--knob_cloudsuite=true ',
        trace_name='cassandra_phase0_core0.trace.xz cassandra_phase0_core0.trace.xz cassandra_phase0_core0.trace.xz cassandra_phase0_core0.trace.xz',
    ),

    dict(
        name='cassandra_phase0_core2',
        bench_args='--knob_cloudsuite=true ',
        trace_name='cassandra_phase0_core2.trace.xz cassandra_phase0_core2.trace.xz cassandra_phase0_core2.trace.xz cassandra_phase0_core2.trace.xz',
    ),

    dict(
        name='cassandra_phase1_core2',
        bench_args='--knob_cloudsuite=true ',
        trace_name='cassandra_phase1_core2.trace.xz cassandra_phase1_core2.trace.xz cassandra_phase1_core2.trace.xz cassandra_phase1_core2.trace.xz',
    ),

    dict(
        name='cassandra_phase2_core1',
        bench_args='--knob_cloudsuite=true ',
        trace_name='cassandra_phase2_core1.trace.xz cassandra_phase2_core1.trace.xz cassandra_phase2_core1.trace.xz cassandra_phase2_core1.trace.xz',
    ),

    dict(
        name='cassandra_phase3_core3',
        bench_args='--knob_cloudsuite=true ',
        trace_name='cassandra_phase3_core3.trace.xz cassandra_phase3_core3.trace.xz cassandra_phase3_core3.trace.xz cassandra_phase3_core3.trace.xz',
    ),

    dict(
        name = 'cassandra_phase4_core2',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cassandra_phase4_core2.trace.xz cassandra_phase4_core2.trace.xz cassandra_phase4_core2.trace.xz cassandra_phase4_core2.trace.xz',
    ),

    dict(
        name = 'cassandra_phase5_core0',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cassandra_phase5_core0.trace.xz cassandra_phase5_core0.trace.xz cassandra_phase5_core0.trace.xz cassandra_phase5_core0.trace.xz',
    ),

    dict(
        name = 'cassandra_phase5_core2',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cassandra_phase5_core2.trace.xz cassandra_phase5_core2.trace.xz cassandra_phase5_core2.trace.xz cassandra_phase5_core2.trace.xz',
    ),

    dict(
        name = 'cloud9_phase0_core0',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase0_core0.trace.xz cloud9_phase0_core0.trace.xz cloud9_phase0_core0.trace.xz cloud9_phase0_core0.trace.xz',
    ),
    
    dict(
        name = 'cloud9_phase1_core2',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase1_core2.trace.xz cloud9_phase1_core2.trace.xz cloud9_phase1_core2.trace.xz cloud9_phase1_core2.trace.xz',
    ),

    dict(
        name = 'cloud9_phase1_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase1_core3.trace.xz cloud9_phase1_core3.trace.xz cloud9_phase1_core3.trace.xz cloud9_phase1_core3.trace.xz',
    ),

    dict(
        name = 'cloud9_phase2_core0',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase2_core0.trace.xz cloud9_phase2_core0.trace.xz cloud9_phase2_core0.trace.xz cloud9_phase2_core0.trace.xz',
    ),

    dict(
        name = 'cloud9_phase2_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase2_core1.trace.xz cloud9_phase2_core1.trace.xz cloud9_phase2_core1.trace.xz cloud9_phase2_core1.trace.xz',
    ),

    dict(
        name = 'cloud9_phase3_core2',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase3_core2.trace.xz cloud9_phase3_core2.trace.xz cloud9_phase3_core2.trace.xz cloud9_phase3_core2.trace.xz',
    ),

    dict(
        name = 'cloud9_phase4_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase4_core3.trace.xz cloud9_phase4_core3.trace.xz cloud9_phase4_core3.trace.xz cloud9_phase4_core3.trace.xz',
    ),

    dict(
        name = 'cloud9_phase5_core2',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'cloud9_phase5_core2.trace.xz cloud9_phase5_core2.trace.xz cloud9_phase5_core2.trace.xz cloud9_phase5_core2.trace.xz',
    ),

    dict(
        name = 'nutch_phase0_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase0_core1.trace.xz nutch_phase0_core1.trace.xz nutch_phase0_core1.trace.xz nutch_phase0_core1.trace.xz',
    ),

    dict(
        name = 'nutch_phase0_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase0_core3.trace.xz nutch_phase0_core3.trace.xz nutch_phase0_core3.trace.xz nutch_phase0_core3.trace.xz',
    ),

    dict(
        name = 'nutch_phase1_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase1_core1.trace.xz nutch_phase1_core1.trace.xz nutch_phase1_core1.trace.xz nutch_phase1_core1.trace.xz',
    ),

    dict(
        name = 'nutch_phase1_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase1_core3.trace.xz nutch_phase1_core3.trace.xz nutch_phase1_core3.trace.xz nutch_phase1_core3.trace.xz',
    ),

    dict(
        name = 'nutch_phase3_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase3_core1.trace.xz nutch_phase3_core1.trace.xz nutch_phase3_core1.trace.xz nutch_phase3_core1.trace.xz',
    ),

    dict(
        name = 'nutch_phase3_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase3_core3.trace.xz nutch_phase3_core3.trace.xz nutch_phase3_core3.trace.xz nutch_phase3_core3.trace.xz',
    ),

    dict(
        name = 'nutch_phase4_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase4_core1.trace.xz nutch_phase4_core1.trace.xz nutch_phase4_core1.trace.xz nutch_phase4_core1.trace.xz',
    ),

    dict(
        name = 'nutch_phase4_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'nutch_phase4_core3.trace.xz nutch_phase4_core3.trace.xz nutch_phase4_core3.trace.xz nutch_phase4_core3.trace.xz',
    ),
    
    dict(
        name = 'streaming_phase0_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase0_core1.trace.xz streaming_phase0_core1.trace.xz streaming_phase0_core1.trace.xz streaming_phase0_core1.trace.xz',
    ),
    dict(
        name = 'streaming_phase1_core0',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase1_core0.trace.xz streaming_phase1_core0.trace.xz streaming_phase1_core0.trace.xz streaming_phase1_core0.trace.xz',
    ),

    dict(
        name = 'streaming_phase1_core2',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase1_core2.trace.xz streaming_phase1_core2.trace.xz streaming_phase1_core2.trace.xz streaming_phase1_core2.trace.xz',
    ),

    dict(
        name = 'streaming_phase2_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase2_core1.trace.xz streaming_phase2_core1.trace.xz streaming_phase2_core1.trace.xz streaming_phase2_core1.trace.xz',
    ),

    dict(
        name = 'streaming_phase2_core3',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase2_core3.trace.xz streaming_phase2_core3.trace.xz streaming_phase2_core3.trace.xz streaming_phase2_core3.trace.xz',
    ),

    dict(
        name = 'streaming_phase3_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase3_core1.trace.xz streaming_phase3_core1.trace.xz streaming_phase3_core1.trace.xz streaming_phase3_core1.trace.xz',
    ),

    dict(
        name = 'streaming_phase4_core1',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase4_core1.trace.xz streaming_phase4_core1.trace.xz streaming_phase4_core1.trace.xz streaming_phase4_core1.trace.xz',
    ),

    dict(
        name = 'streaming_phase5_core0',
        bench_args = '--knob_cloudsuite=true ',
        trace_name = 'streaming_phase5_core0.trace.xz streaming_phase5_core0.trace.xz streaming_phase5_core0.trace.xz streaming_phase5_core0.trace.xz',
    ),

]


ligra_hom = [
        dict(
        name = 'BC_500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BC_26750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BellmanFord_1750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_1750M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_1750M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_1750M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_1750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BellmanFord_4000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_4000M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_4000M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_4000M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_4000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BFS-Bitvector_23000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_23000M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_23000M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_23000M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_23000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BFS-Bitvector_2500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BFSCC_22000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BFSCC_3500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'BFS_21500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz',
    ),  

    dict(
        name = 'BFS_3500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'CF_184750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_184750M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_184750M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_184750M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_184750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'CF_2500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Components_22750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_22750M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_22750M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_22750M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_22750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Components_3500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Components-Shortcut_22000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Components-Shortcut_750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'MIS_21250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'MIS_750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'PageRank_21750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'PageRank_500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'PageRankDelta_1250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'PageRankDelta_24000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Radii_32000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Radii_3500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Triangle_25000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'Triangle_3500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
]

parsec_hom = [  

    dict(
        name = 'canneal_1250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz',
    ),
    
    dict(
        name = 'canneal_4500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'facesim_1500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'facesim_9750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.facesim.simlarge.prebuilt.drop_9750M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_9750M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_9750M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_9750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'fluidanimate_9500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.fluidanimate.simlarge.prebuilt.drop_9500M.length_250M.champsimtrace.xz parsec_2.1.fluidanimate.simlarge.prebuilt.drop_9500M.length_250M.champsimtrace.xz parsec_2.1.fluidanimate.simlarge.prebuilt.drop_9500M.length_250M.champsimtrace.xz parsec_2.1.fluidanimate.simlarge.prebuilt.drop_9500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'fluidanimate_10250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.fluidanimate.simlarge.prebuilt.drop_10250M.length_250M.champsimtrace.xz parsec_2.1.fluidanimate.simlarge.prebuilt.drop_10250M.length_250M.champsimtrace.xz parsec_2.1.fluidanimate.simlarge.prebuilt.drop_10250M.length_250M.champsimtrace.xz parsec_2.1.fluidanimate.simlarge.prebuilt.drop_10250M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'streamcluster_6250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.streamcluster.simlarge.prebuilt.drop_6250M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_6250M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_6250M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_6250M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'streamcluster_14750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.streamcluster.simlarge.prebuilt.drop_14750M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_14750M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_14750M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_14750M.length_250M.champsimtrace.xz',
    ),


    dict(
        name = 'raytrace_23500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.raytrace.simlarge.prebuilt.drop_23500M.length_250M.champsimtrace.xz parsec_2.1.raytrace.simlarge.prebuilt.drop_23500M.length_250M.champsimtrace.xz parsec_2.1.raytrace.simlarge.prebuilt.drop_23500M.length_250M.champsimtrace.xz parsec_2.1.raytrace.simlarge.prebuilt.drop_23500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'raytrace_23750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.raytrace.simlarge.prebuilt.drop_23750M.length_250M.champsimtrace.xz parsec_2.1.raytrace.simlarge.prebuilt.drop_23750M.length_250M.champsimtrace.xz parsec_2.1.raytrace.simlarge.prebuilt.drop_23750M.length_250M.champsimtrace.xz parsec_2.1.raytrace.simlarge.prebuilt.drop_23750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'blackscholes_1750M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.blackscholes.simlarge.prebuilt.drop_1750M.length_250M.champsimtrace.xz parsec_2.1.blackscholes.simlarge.prebuilt.drop_1750M.length_250M.champsimtrace.xz parsec_2.1.blackscholes.simlarge.prebuilt.drop_1750M.length_250M.champsimtrace.xz parsec_2.1.blackscholes.simlarge.prebuilt.drop_1750M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'blackscholes_3000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.blackscholes.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz parsec_2.1.blackscholes.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz parsec_2.1.blackscholes.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz parsec_2.1.blackscholes.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz',
    ),

    dict(    
        name = 'bodytrack_2000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.bodytrack.simlarge.prebuilt.drop_2000M.length_250M.champsimtrace.xz parsec_2.1.bodytrack.simlarge.prebuilt.drop_2000M.length_250M.champsimtrace.xz parsec_2.1.bodytrack.simlarge.prebuilt.drop_2000M.length_250M.champsimtrace.xz parsec_2.1.bodytrack.simlarge.prebuilt.drop_2000M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'bodytrack_3500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.bodytrack.simlarge.prebuilt.drop_3500M.length_250M.champsimtrace.xz parsec_2.1.bodytrack.simlarge.prebuilt.drop_3500M.length_250M.champsimtrace.xz parsec_2.1.bodytrack.simlarge.prebuilt.drop_3500M.length_250M.champsimtrace.xz parsec_2.1.bodytrack.simlarge.prebuilt.drop_3500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'dedup_7250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.dedup.simlarge.prebuilt.drop_7250M.length_250M.champsimtrace.xz parsec_2.1.dedup.simlarge.prebuilt.drop_7250M.length_250M.champsimtrace.xz parsec_2.1.dedup.simlarge.prebuilt.drop_7250M.length_250M.champsimtrace.xz parsec_2.1.dedup.simlarge.prebuilt.drop_7250M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'dedup_29000M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.dedup.simlarge.prebuilt.drop_29000M.length_250M.champsimtrace.xz parsec_2.1.dedup.simlarge.prebuilt.drop_29000M.length_250M.champsimtrace.xz parsec_2.1.dedup.simlarge.prebuilt.drop_29000M.length_250M.champsimtrace.xz parsec_2.1.dedup.simlarge.prebuilt.drop_29000M.length_250M.champsimtrace.xz',
    ),   

    dict(
        name = 'vips_7500M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.vips.simlarge.prebuilt.drop_7500M.length_250M.champsimtrace.xz parsec_2.1.vips.simlarge.prebuilt.drop_7500M.length_250M.champsimtrace.xz parsec_2.1.vips.simlarge.prebuilt.drop_7500M.length_250M.champsimtrace.xz parsec_2.1.vips.simlarge.prebuilt.drop_7500M.length_250M.champsimtrace.xz',
    ),

    dict(
        name = 'vips_25250M',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.vips.simlarge.prebuilt.drop_25250M.length_250M.champsimtrace.xz parsec_2.1.vips.simlarge.prebuilt.drop_25250M.length_250M.champsimtrace.xz parsec_2.1.vips.simlarge.prebuilt.drop_25250M.length_250M.champsimtrace.xz parsec_2.1.vips.simlarge.prebuilt.drop_25250M.length_250M.champsimtrace.xz',
    ),

]

spec_hom = [  
    dict(
        name = '403.gcc-16B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '403.gcc-16B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz',
    ),
    dict(
        name = '410.bwaves-1963B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '410.bwaves-1963B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz',
    ),
    dict(
        name = '429.mcf-184B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-184B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz',
    ),
    dict(
        name = '429.mcf-192B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-192B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz',
    ),
    dict(
        name = '429.mcf-51B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-51B.champsimtrace.xz 429.mcf-51B.champsimtrace.xz 429.mcf-51B.champsimtrace.xz 429.mcf-51B.champsimtrace.xz',
    ),
    dict(
        name = '433.milc-127B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '433.milc-127B.champsimtrace.xz 433.milc-127B.champsimtrace.xz 433.milc-127B.champsimtrace.xz 433.milc-127B.champsimtrace.xz',
    ),
    dict(
        name = '436.cactusADM-1804B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '436.cactusADM-1804B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz',
    ),
    dict(
        name = '437.leslie3d-149B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-149B.champsimtrace.xz 437.leslie3d-149B.champsimtrace.xz 437.leslie3d-149B.champsimtrace.xz 437.leslie3d-149B.champsimtrace.xz',
    ),
    dict(
        name = '437.leslie3d-232B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-232B.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz',
    ),
    dict(
        name = '437.leslie3d-265B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-265B.champsimtrace.xz 437.leslie3d-265B.champsimtrace.xz 437.leslie3d-265B.champsimtrace.xz 437.leslie3d-265B.champsimtrace.xz',
    ),
    dict(
        name = '437.leslie3d-271B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-271B.champsimtrace.xz 437.leslie3d-271B.champsimtrace.xz 437.leslie3d-271B.champsimtrace.xz 437.leslie3d-271B.champsimtrace.xz',
    ),

    dict(
        name = '445.gobmk-30B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '445.gobmk-30B.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz',
    ),

    dict(
        name = '445.gobmk-36B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '445.gobmk-36B.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz',
    ),

    dict(
        name = '450.soplex-247B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '450.soplex-247B.champsimtrace.xz 450.soplex-247B.champsimtrace.xz 450.soplex-247B.champsimtrace.xz 450.soplex-247B.champsimtrace.xz',
    ),
    dict(
        name = '459.GemsFDTD-1211B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-1211B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz',
    ),

    dict(
        name = '459.GemsFDTD-1418B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-1418B.champsimtrace.xz 459.GemsFDTD-1418B.champsimtrace.xz 459.GemsFDTD-1418B.champsimtrace.xz 459.GemsFDTD-1418B.champsimtrace.xz',
    ),

    dict(
        name = '459.GemsFDTD-765B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-765B.champsimtrace.xz 459.GemsFDTD-765B.champsimtrace.xz 459.GemsFDTD-765B.champsimtrace.xz 459.GemsFDTD-765B.champsimtrace.xz',
    ),

    dict(
        name = '462.libquantum-1343B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '462.libquantum-1343B.champsimtrace.xz 462.libquantum-1343B.champsimtrace.xz 462.libquantum-1343B.champsimtrace.xz 462.libquantum-1343B.champsimtrace.xz',
    ),

    dict(
        name = '462.libquantum-714B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '462.libquantum-714B.champsimtrace.xz 462.libquantum-714B.champsimtrace.xz 462.libquantum-714B.champsimtrace.xz 462.libquantum-714B.champsimtrace.xz',
    ),

    dict(
        name = '470.lbm-1274B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '470.lbm-1274B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz',
    ),
    dict(
        name = '471.omnetpp-188B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '471.omnetpp-188B.champsimtrace.xz 471.omnetpp-188B.champsimtrace.xz 471.omnetpp-188B.champsimtrace.xz 471.omnetpp-188B.champsimtrace.xz',
    ),

    dict(
        name = '473.astar-359B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '473.astar-359B.champsimtrace.xz 473.astar-359B.champsimtrace.xz 473.astar-359B.champsimtrace.xz 473.astar-359B.champsimtrace.xz',
    ),

    dict(
        name = '481.wrf-1254B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-1254B.champsimtrace.xz 481.wrf-1254B.champsimtrace.xz 481.wrf-1254B.champsimtrace.xz 481.wrf-1254B.champsimtrace.xz',
    ),

    dict(
        name = '481.wrf-196B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-196B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz',
    ),
    
    dict(
        name = '481.wrf-816B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-816B.champsimtrace.xz 481.wrf-816B.champsimtrace.xz 481.wrf-816B.champsimtrace.xz 481.wrf-816B.champsimtrace.xz',
    ),

    dict(
        name = '482.sphinx3-1297B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-1297B.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz',
    ),

    dict(
        name = '482.sphinx3-1395B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-1395B.champsimtrace.xz 482.sphinx3-1395B.champsimtrace.xz 482.sphinx3-1395B.champsimtrace.xz 482.sphinx3-1395B.champsimtrace.xz',
    ),

    dict(
        name = '483.xalancbmk-127B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '483.xalancbmk-127B.champsimtrace.xz 483.xalancbmk-127B.champsimtrace.xz 483.xalancbmk-127B.champsimtrace.xz 483.xalancbmk-127B.champsimtrace.xz',
    ),

    dict(
        name = '602.gcc_s-1850B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '602.gcc_s-1850B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz',
    ),

    dict(
        name = '602.gcc_s-734B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '602.gcc_s-734B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz',
    ),

    dict(
        name = '603.bwaves_s-2931B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-2931B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz',
    ),

    dict(
        name = '605.mcf_s-994B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '605.mcf_s-994B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz',
    ),
    
    dict(
        name = '607.cactuBSSN_s-2421B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '607.cactuBSSN_s-2421B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz',
    ),

    dict(
        name = '619.lbm_s-2677B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '619.lbm_s-2677B.champsimtrace.xz 619.lbm_s-2677B.champsimtrace.xz 619.lbm_s-2677B.champsimtrace.xz 619.lbm_s-2677B.champsimtrace.xz',
    ),

    dict(
        name = '619.lbm_s-3766B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '619.lbm_s-3766B.champsimtrace.xz 619.lbm_s-3766B.champsimtrace.xz 619.lbm_s-3766B.champsimtrace.xz 619.lbm_s-3766B.champsimtrace.xz',
    ),

    dict(
        name = '619.lbm_s-4268B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '619.lbm_s-4268B.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz',
    ),

    dict(
        name = '620.omnetpp_s-141B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '620.omnetpp_s-141B.champsimtrace.xz 620.omnetpp_s-141B.champsimtrace.xz 620.omnetpp_s-141B.champsimtrace.xz 620.omnetpp_s-141B.champsimtrace.xz',
    ),

    dict(
        name = '620.omnetpp_s-874B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '620.omnetpp_s-874B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz',
    ),

    dict(
        name = '621.wrf_s-6673B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '621.wrf_s-6673B.champsimtrace.xz 621.wrf_s-6673B.champsimtrace.xz 621.wrf_s-6673B.champsimtrace.xz 621.wrf_s-6673B.champsimtrace.xz',
    ),

    dict(
        name = '621.wrf_s-8065B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '621.wrf_s-8065B.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz',
    ),
    
    dict(   
        name = '623.xalancbmk_s-10B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '623.xalancbmk_s-10B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz',
    ),

    dict(
        name = '623.xalancbmk_s-592B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '623.xalancbmk_s-592B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz',
    ),

    dict(
        name = '627.cam4_s-573B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '627.cam4_s-573B.champsimtrace.xz 627.cam4_s-573B.champsimtrace.xz 627.cam4_s-573B.champsimtrace.xz 627.cam4_s-573B.champsimtrace.xz',
    ),

    dict(
        name = '628.pop2_s-17B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '628.pop2_s-17B.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz',
    ),

    dict(
        name = '649.fotonik3d_s-10881B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '649.fotonik3d_s-10881B.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz',
    ),

    dict(
        name = '654.roms_s-1007B',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1007B.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz',
    ),

]


bench_mix = [
    dict(
        name = 'MP_mix_2',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-265B.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz 481.wrf-816B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_5',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1613B.champsimtrace.xz 619.lbm_s-2676B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_7',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-196B.champsimtrace.xz 481.wrf-1281B.champsimtrace.xz 481.wrf-816B.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_10',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-273B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_11',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-455B.champsimtrace.xz 654.roms_s-1070B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_12',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '605.mcf_s-665B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_15',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '627.cam4_s-573B.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz 619.lbm_s-2676B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_16',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-765B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz 459.GemsFDTD-765B.champsimtrace.xz 473.astar-359B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_18',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1390B.champsimtrace.xz 607.cactuBSSN_s-4004B.champsimtrace.xz 619.lbm_s-2677B.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_19',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '473.astar-359B.champsimtrace.xz 605.mcf_s-1644B.champsimtrace.xz 621.wrf_s-6673B.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_21',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '649.fotonik3d_s-10881B.champsimtrace.xz 654.roms_s-293B.champsimtrace.xz 654.roms_s-1390B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_23',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '410.bwaves-1963B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz 433.milc-337B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_24',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1007B.champsimtrace.xz 603.bwaves_s-1740B.champsimtrace.xz 473.astar-359B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_25',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1070B.champsimtrace.xz 482.sphinx3-1100B.champsimtrace.xz 605.mcf_s-665B.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_29',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '620.omnetpp_s-141B.champsimtrace.xz 482.sphinx3-417B.champsimtrace.xz 607.cactuBSSN_s-3477B.champsimtrace.xz 607.cactuBSSN_s-4004B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_32',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '445.gobmk-36B.champsimtrace.xz 654.roms_s-1390B.champsimtrace.xz 482.sphinx3-1395B.champsimtrace.xz 482.sphinx3-1522B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_34',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '605.mcf_s-1536B.champsimtrace.xz 603.bwaves_s-2609B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz 620.omnetpp_s-141B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_36',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '628.pop2_s-17B.champsimtrace.xz 437.leslie3d-149B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz 627.cam4_s-490B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_39',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-1211B.champsimtrace.xz 654.roms_s-1613B.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz 605.mcf_s-1644B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_40',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-2931B.champsimtrace.xz 654.roms_s-294B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz 481.wrf-1281B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_41',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-184B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz 437.leslie3d-273B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_42',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-1740B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz 482.sphinx3-1100B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_45',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '450.soplex-92B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz 654.roms_s-523B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_46',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-816B.champsimtrace.xz 619.lbm_s-3766B.champsimtrace.xz 603.bwaves_s-1740B.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_49',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '605.mcf_s-1644B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz 654.roms_s-1070B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_52',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-271B.champsimtrace.xz 621.wrf_s-6673B.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz 607.cactuBSSN_s-3477B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_54',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '470.lbm-1274B.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz 627.cam4_s-490B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_55',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '619.lbm_s-2676B.champsimtrace.xz 605.mcf_s-665B.champsimtrace.xz 459.GemsFDTD-1169B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_57',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-293B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz 456.hmmer-327B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_59',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '462.libquantum-1343B.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz 605.mcf_s-782B.champsimtrace.xz 450.soplex-247B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_60',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-1491B.champsimtrace.xz 473.astar-359B.champsimtrace.xz 481.wrf-1281B.champsimtrace.xz 450.soplex-92B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_61',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '602.gcc_s-1850B.champsimtrace.xz 429.mcf-22B.champsimtrace.xz 605.mcf_s-1554B.champsimtrace.xz 605.mcf_s-782B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_62',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '607.cactuBSSN_s-4004B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz 603.bwaves_s-1740B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_63',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '607.cactuBSSN_s-3477B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz 459.GemsFDTD-1169B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_64',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '649.fotonik3d_s-8225B.champsimtrace.xz 433.milc-127B.champsimtrace.xz 654.roms_s-294B.champsimtrace.xz 654.roms_s-293B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_65',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-1169B.champsimtrace.xz 605.mcf_s-484B.champsimtrace.xz 654.roms_s-293B.champsimtrace.xz 654.roms_s-1390B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_66',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '620.omnetpp_s-874B.champsimtrace.xz 605.mcf_s-1554B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz 481.wrf-1254B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_67',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '450.soplex-247B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_69',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '605.mcf_s-994B.champsimtrace.xz 602.gcc_s-2226B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz 603.bwaves_s-2609B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_70',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-232B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz 437.leslie3d-273B.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_74',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-192B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz 481.wrf-455B.champsimtrace.xz 654.roms_s-1613B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_75',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '621.wrf_s-6673B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz 437.leslie3d-271B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_76',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '433.milc-127B.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz 619.lbm_s-3766B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_77',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-2609B.champsimtrace.xz 437.leslie3d-265B.champsimtrace.xz 627.cam4_s-573B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_79',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '436.cactusADM-1804B.champsimtrace.xz 459.GemsFDTD-765B.champsimtrace.xz 482.sphinx3-1522B.champsimtrace.xz 459.GemsFDTD-1418B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_82',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-1522B.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz 607.cactuBSSN_s-4004B.champsimtrace.xz 462.libquantum-1343B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_84',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '410.bwaves-2097B.champsimtrace.xz 623.xalancbmk_s-202B.champsimtrace.xz 654.roms_s-1613B.champsimtrace.xz 410.bwaves-2097B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_87',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-51B.champsimtrace.xz 654.roms_s-523B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_89',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-294B.champsimtrace.xz 482.sphinx3-234B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz 619.lbm_s-2676B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_91',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz 649.fotonik3d_s-1176B.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_0M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_92',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.streamcluster.simlarge.prebuilt.drop_4750M.length_250M.champsimtrace.xz 623.xalancbmk_s-202B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_21000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_93',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_22750M.length_250M.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz 437.leslie3d-134B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_95',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_24750M.length_250M.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_96',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-294B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_6000M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_97',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-149B.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_60750M.length_250M.champsimtrace.xz 627.cam4_s-490B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_100',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.fluidanimate.simlarge.prebuilt.drop_9500M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz 605.mcf_s-1536B.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_6000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_101',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_79500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_102',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '450.soplex-92B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_79500M.length_250M.champsimtrace.xz 605.mcf_s-665B.champsimtrace.xz 605.mcf_s-1536B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_103',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_4000M.length_250M.champsimtrace.xz 602.gcc_s-2226B.champsimtrace.xz 607.cactuBSSN_s-4004B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_60750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_104',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz 654.roms_s-294B.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_15500M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_106',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-51B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_51000M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz 603.bwaves_s-1740B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_107',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1613B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_110',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '620.omnetpp_s-874B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 470.lbm-1274B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_111',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-2609B.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz 654.roms_s-1390B.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_116',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '627.cam4_s-573B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz 456.hmmer-327B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_117',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4750M.length_250M.champsimtrace.xz 627.cam4_s-490B.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_154750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_121',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-765B.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_123',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 654.roms_s-293B.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_500M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_124',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_500M.length_250M.champsimtrace.xz 473.astar-359B.champsimtrace.xz 481.wrf-196B.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_126',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_18750M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_52000M.length_250M.champsimtrace.xz 437.leslie3d-273B.champsimtrace.xz 429.mcf-51B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_127',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 607.cactuBSSN_s-3477B.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_154750M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_24750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_128',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_18000M.length_250M.champsimtrace.xz 619.lbm_s-2677B.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_134',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '470.lbm-1274B.champsimtrace.xz 429.mcf-192B.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz 462.libquantum-714B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_136',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-1522B.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz 482.sphinx3-417B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_137',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz 481.wrf-1254B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz 603.bwaves_s-2609B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_138',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '410.bwaves-1963B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_36000M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_139',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz 605.mcf_s-472B.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_142',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '607.cactuBSSN_s-3477B.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz 621.wrf_s-8065B.champsimtrace.xz 603.bwaves_s-2931B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_143',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_60750M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_145',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz 433.milc-127B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_147',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_23750M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_15750M.length_250M.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_22750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_150',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '607.cactuBSSN_s-4004B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_15750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_151',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_24500M.length_250M.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_152',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_4750M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz 619.lbm_s-2677B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_154',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz 654.roms_s-1007B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_158',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-196B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz 481.wrf-816B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_160',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 456.hmmer-327B.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_161',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_36000M.length_250M.champsimtrace.xz 437.leslie3d-134B.champsimtrace.xz 481.wrf-1254B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_5500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_162',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_33750M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_5500M.length_250M.champsimtrace.xz 605.mcf_s-1644B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_164',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '628.pop2_s-17B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_21500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_165',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-1297B.champsimtrace.xz 603.bwaves_s-1740B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_15750M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_166',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_4750M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_167',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_32000M.length_250M.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_168',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '649.fotonik3d_s-8225B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz 621.wrf_s-6673B.champsimtrace.xz 620.omnetpp_s-141B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_169',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-1740B.champsimtrace.xz 482.sphinx3-1100B.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_184750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_170',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_35250M.length_250M.champsimtrace.xz 437.leslie3d-273B.champsimtrace.xz 437.leslie3d-232B.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_171',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_18500M.length_250M.champsimtrace.xz parsec_2.1.streamcluster.simlarge.prebuilt.drop_250M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24500M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_6000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_172',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-271B.champsimtrace.xz 437.leslie3d-271B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_6000M.length_250M.champsimtrace.xz 459.GemsFDTD-1491B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_175',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_4500M.length_250M.champsimtrace.xz 623.xalancbmk_s-10B.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_178',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_24500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_179',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '605.mcf_s-1536B.champsimtrace.xz 607.cactuBSSN_s-2421B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_51000M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_23750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_181',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_18000M.length_250M.champsimtrace.xz 482.sphinx3-417B.champsimtrace.xz 607.cactuBSSN_s-4004B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_182',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz 481.wrf-455B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_183',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 429.mcf-51B.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_188',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-455B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz 619.lbm_s-2676B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_191',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-232B.champsimtrace.xz 605.mcf_s-1644B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_33750M.length_250M.champsimtrace.xz 649.fotonik3d_s-1176B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_195',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_1750M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4750M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_197',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_20250M.length_250M.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_21750M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_3000M.length_250M.champsimtrace.xz 410.bwaves-2097B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_198',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '433.milc-127B.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_18750M.length_250M.champsimtrace.xz 473.astar-359B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_7500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_199',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz 481.wrf-816B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_23750M.length_250M.champsimtrace.xz 429.mcf-192B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_200',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '473.astar-359B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_5500M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_500M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_201',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 649.fotonik3d_s-10881B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_24000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_202',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '649.fotonik3d_s-10881B.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz 437.leslie3d-265B.champsimtrace.xz 437.leslie3d-149B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_205',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-234B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_33750M.length_250M.champsimtrace.xz 482.sphinx3-1297B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_207',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '459.GemsFDTD-1418B.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 437.leslie3d-271B.champsimtrace.xz 623.xalancbmk_s-592B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_208',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 620.omnetpp_s-874B.champsimtrace.xz 410.bwaves-2097B.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_211',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_51000M.length_250M.champsimtrace.xz 450.soplex-247B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_212',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 459.GemsFDTD-1169B.champsimtrace.xz 473.astar-359B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_215',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '471.omnetpp-188B.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz 482.sphinx3-1100B.champsimtrace.xz 654.roms_s-294B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_220',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-184B.champsimtrace.xz 445.gobmk-36B.champsimtrace.xz 602.gcc_s-1850B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_221',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '482.sphinx3-417B.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz 619.lbm_s-2676B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_222',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '603.bwaves_s-2931B.champsimtrace.xz 436.cactusADM-1804B.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz 481.wrf-1281B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_223',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '481.wrf-816B.champsimtrace.xz 459.GemsFDTD-1418B.champsimtrace.xz 459.GemsFDTD-1491B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_35250M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_224',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_500M.length_250M.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz 654.roms_s-293B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_226',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '445.gobmk-36B.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_22000M.length_250M.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_227',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 654.roms_s-1070B.champsimtrace.xz 403.gcc-16B.champsimtrace.xz 437.leslie3d-273B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_228',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_79500M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_35250M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_26750M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_20250M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_229',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '623.xalancbmk_s-592B.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_52000M.length_250M.champsimtrace.xz ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_230',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz 459.GemsFDTD-1169B.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 481.wrf-196B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_231',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz 450.soplex-247B.champsimtrace.xz 429.mcf-184B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_233',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 482.sphinx3-1522B.champsimtrace.xz 605.mcf_s-484B.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_235',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_60750M.length_250M.champsimtrace.xz ligra_Components.com-lj.ungraph.gcc_6.3.0_O3.drop_23750M.length_250M.champsimtrace.xz 459.GemsFDTD-1211B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_238',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_5500M.length_250M.champsimtrace.xz 627.cam4_s-573B.champsimtrace.xz 654.roms_s-293B.champsimtrace.xz 619.lbm_s-4268B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_240',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_18000M.length_250M.champsimtrace.xz 607.cactuBSSN_s-4004B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_79500M.length_250M.champsimtrace.xz 450.soplex-247B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_241',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '602.gcc_s-734B.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_15750M.length_250M.champsimtrace.xz 603.bwaves_s-1740B.champsimtrace.xz 459.GemsFDTD-765B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_244',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '623.xalancbmk_s-10B.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_15500M.length_250M.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_18000M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_246',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '436.cactusADM-1804B.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 437.leslie3d-134B.champsimtrace.xz 433.milc-337B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_247',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_15750M.length_250M.champsimtrace.xz 481.wrf-196B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_25000M.length_250M.champsimtrace.xz 628.pop2_s-17B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_253',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_Triangle.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_4000M.length_250M.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_255',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '620.omnetpp_s-141B.champsimtrace.xz 654.roms_s-523B.champsimtrace.xz 603.bwaves_s-2609B.champsimtrace.xz parsec_2.1.canneal.simlarge.prebuilt.drop_4750M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_258',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '429.mcf-192B.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 456.hmmer-327B.champsimtrace.xz ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_2500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_260',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '450.soplex-247B.champsimtrace.xz 605.mcf_s-994B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_7500M.length_250M.champsimtrace.xz 654.roms_s-1390B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_262',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-1070B.champsimtrace.xz ligra_BellmanFord.com-lj.ungraph.gcc_6.3.0_O3.drop_1750M.length_250M.champsimtrace.xz ligra_PageRankDelta.com-lj.ungraph.gcc_6.3.0_O3.drop_1250M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_263',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '607.cactuBSSN_s-2421B.champsimtrace.xz ligra_PageRank.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz parsec_2.1.facesim.simlarge.prebuilt.drop_1500M.length_250M.champsimtrace.xz 605.mcf_s-782B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_266',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'parsec_2.1.canneal.simlarge.prebuilt.drop_1250M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz 445.gobmk-30B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_273',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_5000M.length_250M.champsimtrace.xz 602.gcc_s-734B.champsimtrace.xz 450.soplex-92B.champsimtrace.xz ligra_Radii.com-lj.ungraph.gcc_6.3.0_O3.drop_18000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_274',
        bench_args = '--warmup_instructions=0 ',
        trace_name = 'ligra_CF.com-lj.ungraph.gcc_6.3.0_O3.drop_184750M.length_250M.champsimtrace.xz ligra_BFS-Bitvector.com-lj.ungraph.gcc_6.3.0_O3.drop_18000M.length_250M.champsimtrace.xz 605.mcf_s-782B.champsimtrace.xz ligra_BFSCC.com-lj.ungraph.gcc_6.3.0_O3.drop_17000M.length_250M.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_275',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '437.leslie3d-134B.champsimtrace.xz 619.lbm_s-2676B.champsimtrace.xz ligra_BC.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz 654.roms_s-1070B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_277',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '649.fotonik3d_s-7084B.champsimtrace.xz 627.cam4_s-490B.champsimtrace.xz ligra_Components-Shortcut.com-lj.ungraph.gcc_6.3.0_O3.drop_750M.length_250M.champsimtrace.xz 410.bwaves-1963B.champsimtrace.xz',
    ),
    dict(
        name = 'MP_mix_278',
        bench_args = '--warmup_instructions=0 ',
        trace_name = '654.roms_s-523B.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_3500M.length_250M.champsimtrace.xz ligra_MIS.com-lj.ungraph.gcc_6.3.0_O3.drop_21250M.length_250M.champsimtrace.xz ligra_BFS.com-lj.ungraph.gcc_6.3.0_O3.drop_21500M.length_250M.champsimtrace.xz',
    ),
]


all_benchmarks = [[bench_mix,"bench_mix"],[cloudsuite_hom,"cloud_hom"],[ligra_hom,"ligra_hom"],[parsec_hom,"parsec_hom"],[spec_hom,"spec_hom"]]
# all_benchmarks = [[bench_mix,"bench_mix"]]
#,[cloudsuite_hom,"cloud_hom"],[ligra_hom,"ligra_hom"],[parsec_hom,"parsec_hom"],[spec_hom,"spec_hom"]]
