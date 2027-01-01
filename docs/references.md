# Classified references

Every source cited by the two atlas files, grouped by topic. The IDs (such as `G08`) are the ones already used in the atlas, so existing citations keep working; they are never renumbered or reused. `G14` was never assigned.

For reading, [references.html](references.html) shows the same list with search, filters and clickable links. It is generated from this file by `scripts/build_html.py`; edit this file, not the HTML.

Bibliographic details were retrieved on 31 December 2026 from Europe PMC, PubMed, bioRxiv and the ModelDB interface. They were not typed from memory. `G38` to `G45` and `C20` to `C27` were added on 1 January 2027 from PubMed. No paper in sections 1 to 13 carried a retraction notice in its Europe PMC or PubMed record on the date it was retrieved. The papers behind the ModelDB archives were not checked for this.

Each entry ends with two tags:

- **Species**, from PubMed's subject headings, or from the paper itself for `C27`, which has none. "Not tagged" means PubMed lists neither mouse nor rat.
- **Access**: how much of the paper was available for checking. *Full text* means the atlas values we looked up were searched for in the body of the paper. *Abstract* means the body has not been read, so only claims the abstract supports can be confirmed. Per-claim results are in [verification.md](verification.md).

## Contents

1. [Glomerular anatomy and cell counts](#1-glomerular-anatomy-and-cell-counts)
2. [Glomerular cell types and circuits](#2-glomerular-cell-types-and-circuits)
3. [Olfactory nerve synapse](#3-olfactory-nerve-synapse)
4. [Mitral and tufted cell output](#4-mitral-and-tufted-cell-output)
5. [Deep bulb inhibition, cortical feedback and neuromodulation](#5-deep-bulb-inhibition-cortical-feedback-and-neuromodulation)
6. [Bulb-to-cortex connectivity](#6-bulb-to-cortex-connectivity)
7. [Piriform cell types and dendrites](#7-piriform-cell-types-and-dendrites)
8. [Piriform synapses, circuits and neuron counts](#8-piriform-synapses-circuits-and-neuron-counts)
9. [Long-range inputs to piriform cortex](#9-long-range-inputs-to-piriform-cortex)
10. [Odour coding](#10-odour-coding)
11. [Plasticity, learning and neuromodulation](#11-plasticity-learning-and-neuromodulation)
12. [Sleep, sharp waves and oscillations](#12-sleep-sharp-waves-and-oscillations)
13. [Computational papers](#13-computational-papers)
14. [ModelDB archives](#14-modeldb-archives)
15. [Datasets](#15-datasets)
16. [Supporting papers without an atlas ID](#16-supporting-papers-without-an-atlas-id)

## 1. Glomerular anatomy and cell counts

How many glomeruli and cells there are, their sizes, and how sensory axons end in glomeruli.

- **G01** Weng Y, Zapiec B, Paredes R et al. (2025). Glomeruli of the Mouse Olfactory Bulb: Numbers, Sizes, Shapes. *Eur J Neurosci 62:e70327*. [doi:10.1111/ejn.70327](https://doi.org/10.1111/ejn.70327), PMID 41362138. [mouse; full text]
- **G02** Royet JP, Souchier C, Jourdan F et al. (1988). Morphometric study of the glomerular population in the mouse olfactory bulb: numerical density and size distribution along the rostrocaudal axis. *J Comp Neurol 270:559-568*. [doi:10.1002/cne.902700409](https://doi.org/10.1002/cne.902700409), PMID 3372747. [mouse; full text]
- **G03** Bressel OC, Khan M, Mombaerts P (2016). Linear correlation between the number of olfactory sensory neurons expressing a given mouse odorant receptor gene and the total volume of the corresponding glomeruli in the olfactory bulb. *J Comp Neurol 524:199-209*. [doi:10.1002/cne.23835](https://doi.org/10.1002/cne.23835), PMID 26100963. [mouse; full text]
- **G05** Richard MB, Taylor SR, Greer CA (2010). Age-induced disruption of selective olfactory bulb synaptic circuits. *Proc Natl Acad Sci U S A 107:15613-15618*. [doi:10.1073/pnas.1007931107](https://doi.org/10.1073/pnas.1007931107), PMID 20679234. [mouse; full text]
- **G23** Hálasz N, Greer CA (1993). Terminal arborizations of olfactory nerve fibers in the glomeruli of the olfactory bulb. *J Comp Neurol 337:307-316*. [doi:10.1002/cne.903370211](https://doi.org/10.1002/cne.903370211), PMID 8277004. [rat; full text]

## 2. Glomerular cell types and circuits

External tufted, periglomerular and superficial short-axon cells, and the synapses among them and onto mitral/tufted cells.

- **G04** Linster C, Cleland TA (2009). Glomerular microcircuits in the olfactory bulb. *Neural Netw 22:1169-1173*. [doi:10.1016/j.neunet.2009.07.013](https://doi.org/10.1016/j.neunet.2009.07.013), PMID 19646847. [review; full text]
- **G06** Karnup SV, Hayar A, Shipley MT et al. (2006). Spontaneous field potentials in the glomeruli of the olfactory bulb: the leading role of juxtaglomerular cells. *Neuroscience 142:203-221*. [doi:10.1016/j.neuroscience.2006.05.068](https://doi.org/10.1016/j.neuroscience.2006.05.068), PMID 16876327. [rat; full text]
- **G07** Shao Z, Puche AC, Kiyokage E et al. (2009). Two GABAergic intraglomerular circuits differentially regulate tonic and phasic presynaptic inhibition of olfactory nerve terminals. *J Neurophysiol 101:1988-2001*. [doi:10.1152/jn.91116.2008](https://doi.org/10.1152/jn.91116.2008), PMID 19225171. [mouse; full text]
- **G09** Hayar A, Karnup S, Shipley MT et al. (2004). Olfactory bulb glomeruli: external tufted cells intrinsically burst at theta frequency and are entrained by patterned olfactory input. *J Neurosci 24:1190-1199*. [doi:10.1523/jneurosci.4714-03.2004](https://doi.org/10.1523/jneurosci.4714-03.2004), PMID 14762137. [rat; full text]
- **G10** Hayar A, Karnup S, Ennis M et al. (2004). External tufted cells: a major excitatory element that coordinates glomerular activity. *J Neurosci 24:6676-6685*. [doi:10.1523/jneurosci.1367-04.2004](https://doi.org/10.1523/jneurosci.1367-04.2004), PMID 15282270. [rat; full text]
- **G12** De Saint Jan D, Hirnet D, Westbrook GL et al. (2009). External tufted cells drive the output of olfactory bulb glomeruli. *J Neurosci 29:2043-2052*. [doi:10.1523/jneurosci.5317-08.2009](https://doi.org/10.1523/jneurosci.5317-08.2009), PMID 19228958. [mouse; full text]
- **G15** Kiyokage E, Pan YZ, Shao Z et al. (2010). Molecular identity of periglomerular and short axon cells. *J Neurosci 30:1185-1196*. [doi:10.1523/jneurosci.3497-09.2010](https://doi.org/10.1523/jneurosci.3497-09.2010), PMID 20089927. [mouse; full text]
- **G16** Banerjee A, Marbach F, Anselmi F et al. (2015). An Interglomerular Circuit Gates Glomerular Output and Implements Gain Control in the Mouse Olfactory Bulb. *Neuron 87:193-207*. [doi:10.1016/j.neuron.2015.06.019](https://doi.org/10.1016/j.neuron.2015.06.019), PMID 26139373. [mouse; full text]
- **G17** Benito N, Gaborieau E, Sanz Diez A et al. (2018). A Pool of Postnatally Generated Interneurons Persists in an Immature Stage in the Olfactory Bulb. *J Neurosci 38:9870-9882*. [doi:10.1523/jneurosci.1216-18.2018](https://doi.org/10.1523/jneurosci.1216-18.2018), PMID 30282727. [mouse; full text]
- **G20** Vaaga CE, Yorgason JT, Williams JT et al. (2017). Presynaptic gain control by endogenous cotransmission of dopamine and GABA in the olfactory bulb. *J Neurophysiol 117:1163-1170*. [doi:10.1152/jn.00694.2016](https://doi.org/10.1152/jn.00694.2016), PMID 28031402. [mouse; full text]
- **G21** Whitesell JD, Sorensen KA, Jarvie BC et al. (2013). Interglomerular lateral inhibition targeted on external tufted cells in the olfactory bulb. *J Neurosci 33:1552-1563*. [doi:10.1523/jneurosci.3410-12.2013](https://doi.org/10.1523/jneurosci.3410-12.2013), PMID 23345229. [rat; full text]
- **G25** Krosnowski K, Ashby S, Sathyanesan A et al. (2012). Diverse populations of intrinsic cholinergic interneurons in the mouse olfactory bulb. *Neuroscience 213:161-178*. [doi:10.1016/j.neuroscience.2012.04.024](https://doi.org/10.1016/j.neuroscience.2012.04.024), PMID 22525133. [mouse; full text]
- **G26** Gire DH, Franks KM, Zak JD et al. (2012). Mitral cells in the olfactory bulb are mainly excited through a multistep signaling path. *J Neurosci 32:2964-2975*. [doi:10.1523/jneurosci.5580-11.2012](https://doi.org/10.1523/jneurosci.5580-11.2012), PMID 22378870. [mouse + rat; full text]
- **G27** Gire DH, Zak JD, Bourne JN et al. (2019). Balancing Extrasynaptic Excitation and Synaptic Inhibition within Olfactory Bulb Glomeruli. *eNeuro 6:ENEURO.0247-19.2019*. [doi:10.1523/eneuro.0247-19.2019](https://doi.org/10.1523/eneuro.0247-19.2019), PMID 31345999. [rat; full text]
- **G28** Hayar A, Shipley MT, Ennis M (2005). Olfactory bulb external tufted cells are synchronized by multiple intraglomerular mechanisms. *J Neurosci 25:8197-8208*. [doi:10.1523/jneurosci.2374-05.2005](https://doi.org/10.1523/jneurosci.2374-05.2005), PMID 16148227. [rat; full text]
- **G29** Murphy GJ, Darcy DP, Isaacson JS (2005). Intraglomerular inhibition: signaling mechanisms of an olfactory microcircuit. *Nat Neurosci 8:354-364*. [doi:10.1038/nn1403](https://doi.org/10.1038/nn1403), PMID 15696160. [rat; full text]
- **G30** Zhou Z, Belluscio L (2008). Intrabulbar projecting external tufted cells mediate a timing-based mechanism that dynamically gates olfactory bulb output. *J Neurosci 28:9920-9928*. [doi:10.1523/jneurosci.3082-08.2008](https://doi.org/10.1523/jneurosci.3082-08.2008), PMID 18829950. [mouse; full text]
- **G38** Christie JM, Bark C, Hormuzdi SG et al. (2005). Connexin36 mediates spike synchrony in olfactory bulb glomeruli. *Neuron 46:761-772*. [doi:10.1016/j.neuron.2005.04.030](https://doi.org/10.1016/j.neuron.2005.04.030), PMID 15924862. [mouse; full text]
- **G39** Najac M, Sanz Diez A, Kumar A et al. (2015). Intraglomerular lateral inhibition promotes spike timing variability in principal neurons of the olfactory bulb. *J Neurosci 35:4319-4331*. [doi:10.1523/jneurosci.2181-14.2015](https://doi.org/10.1523/jneurosci.2181-14.2015), PMID 25762678. [mouse; full text]
- **G40** Liu S, Puche AC, Shipley MT (2016). The Interglomerular Circuit Potently Inhibits Olfactory Bulb Output Neurons by Both Direct and Indirect Pathways. *J Neurosci 36:9604-9617*. [doi:10.1523/jneurosci.1763-16.2016](https://doi.org/10.1523/jneurosci.1763-16.2016), PMID 27629712. [mouse; full text]

## 3. Olfactory nerve synapse

Transmitter release from sensory axon terminals and its regulation by experience.

- **G11** Murphy GJ, Glickfeld LL, Balsen Z et al. (2004). Sensory neuron signaling to the brain: properties of transmitter release from olfactory nerve terminals. *J Neurosci 24:3023-3030*. [doi:10.1523/jneurosci.5745-03.2004](https://doi.org/10.1523/jneurosci.5745-03.2004), PMID 15044541. [rat; full text]
- **G33** Vaaga CE, Westbrook GL (2016). Parallel processing of afferent olfactory sensory information. *J Physiol 594:6715-6732*. [doi:10.1113/jp272755](https://doi.org/10.1113/jp272755), PMID 27377344. [mouse; full text]
- **G34** Tyler WJ, Petzold GC, Pal SK et al. (2007). Experience-dependent modification of primary sensory synapses in the mammalian olfactory bulb. *J Neurosci 27:9427-9438*. [doi:10.1523/jneurosci.0664-07.2007](https://doi.org/10.1523/jneurosci.0664-07.2007), PMID 17728456. [rat; full text]

## 4. Mitral and tufted cell output

Intrinsic properties, sniff timing and cortical projections of the bulb output neurons.

- **G08** Burton SD, Urban NN (2014). Greater excitability and firing irregularity of tufted cells underlies distinct afferent-evoked activity of olfactory bulb mitral and tufted cells. *J Physiol 592:2097-2118*. [doi:10.1113/jphysiol.2013.269886](https://doi.org/10.1113/jphysiol.2013.269886), PMID 24614745. [mouse; full text]
- **G13** Fukunaga I, Berning M, Kollo M et al. (2012). Two distinct channels of olfactory bulb output. *Neuron 75:320-329*. [doi:10.1016/j.neuron.2012.05.017](https://doi.org/10.1016/j.neuron.2012.05.017), PMID 22841316. [mouse; full text]
- **G32** Shusterman R, Smear MC, Koulakov AA et al. (2011). Precise olfactory responses tile the sniff cycle. *Nat Neurosci 14:1039-1044*. [doi:10.1038/nn.2877](https://doi.org/10.1038/nn.2877), PMID 21765422. [mouse; full text]
- **G36** Igarashi KM, Ieki N, An M et al. (2012). Parallel mitral and tufted cell pathways route distinct odor information to different targets in the olfactory cortex. *J Neurosci 32:7970-7985*. [doi:10.1523/jneurosci.0154-12.2012](https://doi.org/10.1523/jneurosci.0154-12.2012), PMID 22674272. [mouse; full text]

## 5. Deep bulb inhibition, cortical feedback and neuromodulation

Granule cells, parvalbumin cells of the external plexiform layer, feedback from cortex, and inputs from the basal forebrain, raphe and locus coeruleus.

- **G18** Isaacson JS, Strowbridge BW (1998). Olfactory reciprocal synapses: dendritic signaling in the CNS. *Neuron 20:749-761*. [doi:10.1016/s0896-6273(00)81013-2](https://doi.org/10.1016/s0896-6273(00)81013-2), PMID 9581766. [rat; full text]
- **G19** Burton SD (2017). Inhibitory circuits of the mammalian main olfactory bulb. *J Neurophysiol 118:2034-2051*. [doi:10.1152/jn.00109.2017](https://doi.org/10.1152/jn.00109.2017), PMID 28724776. [review; full text]
- **G22** Boyd AM, Sturgill JF, Poo C et al. (2012). Cortical feedback control of olfactory bulb circuits. *Neuron 76:1161-1174*. [doi:10.1016/j.neuron.2012.10.020](https://doi.org/10.1016/j.neuron.2012.10.020), PMID 23259951. [mouse; full text]
- **G24** Kato HK, Gillet SN, Peters AJ et al. (2013). Parvalbumin-expressing interneurons linearly control olfactory bulb output. *Neuron 80:1218-1231*. [doi:10.1016/j.neuron.2013.08.036](https://doi.org/10.1016/j.neuron.2013.08.036), PMID 24239124. [mouse; full text]
- **G31** Lage-Rupprecht V, Zhou L, Bianchini G et al. (2020). Presynaptic NMDARs cooperate with local spikes toward GABA release from the reciprocal olfactory bulb granule cell spine. *Elife 9:e63737*. [doi:10.7554/elife.63737](https://doi.org/10.7554/elife.63737), PMID 33252329. [rat; full text]
- **G41** Sanz Diez A, Najac M, De Saint Jan D (2019). Basal forebrain GABAergic innervation of olfactory bulb periglomerular interneurons. *J Physiol 597:2547-2563*. [doi:10.1113/jp277811](https://doi.org/10.1113/jp277811), PMID 30920662. [mouse; full text]
- **G42** Case DT, Burton SD, Gedeon JY et al. (2017). Layer- and cell type-selective co-transmission by a basal forebrain cholinergic projection to the olfactory bulb. *Nat Commun 8:652*. [doi:10.1038/s41467-017-00765-4](https://doi.org/10.1038/s41467-017-00765-4), PMID 28935940. [mouse; full text]
- **G43** Castillo PE, Carleton A, Vincent JD et al. (1999). Multiple and opposing roles of cholinergic transmission in the main olfactory bulb. *J Neurosci 19:9180-9191*. [doi:10.1523/jneurosci.19-21-09180.1999](https://doi.org/10.1523/jneurosci.19-21-09180.1999), PMID 10531421. [mouse; full text]
- **G44** Kapoor V, Provost AC, Agarwal P et al. (2016). Activation of raphe nuclei triggers rapid and distinct effects on parallel olfactory bulb output channels. *Nat Neurosci 19:271-282*. [doi:10.1038/nn.4219](https://doi.org/10.1038/nn.4219), PMID 26752161. [mouse; full text]
- **G45** Zhou FW, Dong HW, Ennis M (2016). Activation of β-noradrenergic receptors enhances rhythmic bursting in mouse olfactory bulb external tufted cells. *J Neurophysiol 116:2604-2614*. [doi:10.1152/jn.00034.2016](https://doi.org/10.1152/jn.00034.2016), PMID 27628203. [mouse; full text]

## 6. Bulb-to-cortex connectivity

How mitral/tufted axons are distributed over, and converge on, piriform neurons.

- **C07** Davison IG, Ehlers MD (2011). Neural circuit mechanisms for pattern detection and feature combination in olfactory cortex. *Neuron 70:82-94*. [doi:10.1016/j.neuron.2011.02.047](https://doi.org/10.1016/j.neuron.2011.02.047), PMID 21482358. [mouse; full text]
- **C08** Sosulski DL, Bloom ML, Cutforth T et al. (2011). Distinct representations of olfactory information in different cortical centres. *Nature 472:213-216*. [doi:10.1038/nature09868](https://doi.org/10.1038/nature09868), PMID 21451525. [mouse; full text]
- **C09** Miyamichi K, Amat F, Moussavi F et al. (2011). Cortical representations of olfactory input by trans-synaptic tracing. *Nature 472:191-196*. [doi:10.1038/nature09714](https://doi.org/10.1038/nature09714), PMID 21179085. [mouse; full text]
- **C10** Franks KM, Isaacson JS (2006). Strong single-fiber sensory inputs to olfactory cortex: implications for olfactory coding. *Neuron 49:357-363*. [doi:10.1016/j.neuron.2005.12.026](https://doi.org/10.1016/j.neuron.2005.12.026), PMID 16446140. [rat; full text]

## 7. Piriform cell types and dendrites

Classification, intrinsic properties and dendritic integration.

- **C02** Suzuki N, Bekkers JM (2006). Neural coding by two classes of principal cells in the mouse piriform cortex. *J Neurosci 26:11938-11947*. [doi:10.1523/jneurosci.3473-06.2006](https://doi.org/10.1523/jneurosci.3473-06.2006), PMID 17108168. [mouse; full text]
- **C03** Suzuki N, Bekkers JM (2010). Distinctive classes of GABAergic interneurons provide layer-specific phasic inhibition in the anterior piriform cortex. *Cereb Cortex 20:2971-2984*. [doi:10.1093/cercor/bhq046](https://doi.org/10.1093/cercor/bhq046), PMID 20457693. [mouse; full text]
- **C06** Suzuki N, Bekkers JM (2010). Inhibitory neurons in the anterior piriform cortex of the mouse: classification using molecular markers. *J Comp Neurol 518:1670-1687*. [doi:10.1002/cne.22295](https://doi.org/10.1002/cne.22295), PMID 20235162. [mouse; full text]
- **C15** Bathellier B, Margrie TW, Larkum ME (2009). Properties of piriform cortex pyramidal cell dendrites: implications for olfactory circuit design. *J Neurosci 29:12641-12652*. [doi:10.1523/jneurosci.1124-09.2009](https://doi.org/10.1523/jneurosci.1124-09.2009), PMID 19812339. [rat; full text]
- **C16** Kumar A, Schiff O, Barkai E et al. (2018). NMDA spikes mediate amplification of inputs in the rat piriform cortex. *Elife 7:e38446*. [doi:10.7554/elife.38446](https://doi.org/10.7554/elife.38446), PMID 30575520. [rat; full text]
- **C18** Nagappan S, Franks KM (2021). Parallel processing by distinct classes of principal neurons in the olfactory cortex. *Elife 10:e73668*. [doi:10.7554/elife.73668](https://doi.org/10.7554/elife.73668), PMID 34913870. [mouse; full text]
- **C19** Zeppilli S, Gurrola AO, Demetci P et al. (2025). Single-cell genomics of the mouse olfactory cortex reveals contrasts with neocortex and ancestral signatures of cell type evolution. *Nat Neurosci 28:937-948*. [doi:10.1038/s41593-025-01924-3](https://doi.org/10.1038/s41593-025-01924-3), PMID 40200010. [mouse; full text]

## 8. Piriform synapses, circuits and neuron counts

Afferent, recurrent and inhibitory connections within piriform cortex, and its quantitative anatomy.

- **C01** Suzuki N, Bekkers JM (2011). Two layers of synaptic processing by principal neurons in piriform cortex. *J Neurosci 31:2156-2166*. [doi:10.1523/jneurosci.5430-10.2011](https://doi.org/10.1523/jneurosci.5430-10.2011), PMID 21307252. [mouse; full text]
- **C04** Franks KM, Russo MJ, Sosulski DL et al. (2011). Recurrent circuitry dynamically shapes the activation of piriform cortex. *Neuron 72:49-56*. [doi:10.1016/j.neuron.2011.08.020](https://doi.org/10.1016/j.neuron.2011.08.020), PMID 21982368. [mouse; full text]
- **C05** Suzuki N, Bekkers JM (2012). Microcircuits mediating feedforward and feedback synaptic inhibition in the piriform cortex. *J Neurosci 32:919-931*. [doi:10.1523/jneurosci.4112-11.2012](https://doi.org/10.1523/jneurosci.4112-11.2012), PMID 22262890. [mouse; full text]
- **C11** Choy JMC, Suzuki N, Shima Y et al. (2017). Optogenetic Mapping of Intracortical Circuits Originating from Semilunar Cells in the Piriform Cortex. *Cereb Cortex 27:589-601*. [doi:10.1093/cercor/bhv258](https://doi.org/10.1093/cercor/bhv258), PMID 26503263. [mouse; full text]
- **C13** Stokes CC, Isaacson JS (2010). From dendrite to soma: dynamic routing of inhibition by complementary interneuron microcircuits in olfactory cortex. *Neuron 67:452-465*. [doi:10.1016/j.neuron.2010.06.029](https://doi.org/10.1016/j.neuron.2010.06.029), PMID 20696382. [rat; full text]
- **C17** Srinivasan S, Stevens CF (2018). The distributed circuit within the piriform cortex makes odor discrimination robust. *J Comp Neurol 526:2725-2743*. [doi:10.1002/cne.24492](https://doi.org/10.1002/cne.24492), PMID 30014545. [mouse; full text]
- **X01** Srinivasan S, Stevens CF (2017). A quantitative description of the mouse piriform cortex. *bioRxiv*. [doi:10.1101/099002](https://doi.org/10.1101/099002). [mouse; preprint; full text]
- **C20** Large AM, Vogler NW, Mielo S et al. (2016). Balanced feedforward inhibition and dominant recurrent inhibition in olfactory cortex. *Proc Natl Acad Sci U S A 113:2276-2281*. [doi:10.1073/pnas.1519295113](https://doi.org/10.1073/pnas.1519295113), PMID 26858458. [mouse; full text]
- **C21** Jiang HH, Guo A, Chiu A et al. (2021). Target-specific control of piriform cortical output via distinct inhibitory circuits. *FASEB J 35:e21944*. [doi:10.1096/fj.202100757r](https://doi.org/10.1096/fj.202100757r), PMID 34569087. [mouse; full text]
- **C22** Large AM, Kunz NA, Mielo SL et al. (2016). Inhibition by Somatostatin Interneurons in Olfactory Cortex. *Front Neural Circuits 10:62*. [doi:10.3389/fncir.2016.00062](https://doi.org/10.3389/fncir.2016.00062), PMID 27582691. [mouse; full text]
- **C23** Canto-Bustos M, Friason FK, Bassi C et al. (2022). Disinhibitory Circuitry Gates Associative Synaptic Plasticity in Olfactory Cortex. *J Neurosci 42:2942-2950*. [doi:10.1523/jneurosci.1369-21.2021](https://doi.org/10.1523/jneurosci.1369-21.2021), PMID 35181596. [mouse; full text]

## 9. Long-range inputs to piriform cortex

Fibres from the opposite piriform cortex, the anterior olfactory nucleus, entorhinal cortex and amygdala.

- **C24** Haberly LB, Price JL (1978). Association and commissural fiber systems of the olfactory cortex of the rat. *J Comp Neurol 178:711-740*. [doi:10.1002/cne.901780408](https://doi.org/10.1002/cne.901780408), PMID 632378. [rat; full text]
- **C25** Pedroncini O, Federman N, Marin-Burgin A (2024). Lateral entorhinal cortex afferents reconfigure the activity in piriform cortex circuits. *Proc Natl Acad Sci U S A 121:e2414038121*. [doi:10.1073/pnas.2414038121](https://doi.org/10.1073/pnas.2414038121), PMID 39570314. [mouse; full text]
- **C26** Russo MJ, Franks KM, Oghaz R et al. (2020). Synaptic Organization of Anterior Olfactory Nucleus Inputs to Piriform Cortex. *J Neurosci 40:9414-9425*. [doi:10.1523/jneurosci.0965-20.2020](https://doi.org/10.1523/jneurosci.0965-20.2020), PMID 33115926. [mouse; full text]
- **C27** Hagiwara A, Pal SK, Sato TF et al. (2012). Optophysiological analysis of associational circuits in the olfactory cortex. *Front Neural Circuits 6:18*. [doi:10.3389/fncir.2012.00018](https://doi.org/10.3389/fncir.2012.00018), PMID 22529781. [rat, some mouse anatomy; full text]

## 10. Odour coding

How odours are represented in piriform activity, and how stable that is.

- **C12** Poo C, Isaacson JS (2009). Odor representations in olfactory cortex: "sparse" coding, global inhibition, and oscillations. *Neuron 62:850-861*. [doi:10.1016/j.neuron.2009.05.022](https://doi.org/10.1016/j.neuron.2009.05.022), PMID 19555653. [rat; full text]
- **C14** Stettler DD, Axel R (2009). Representations of odor in the piriform cortex. *Neuron 63:854-864*. [doi:10.1016/j.neuron.2009.09.005](https://doi.org/10.1016/j.neuron.2009.09.005), PMID 19778513. [mouse; full text] Erratum: Neuron 2009;64(2):292.
- **S04** Bolding KA, Franks KM (2018). Recurrent cortical circuits implement concentration-invariant odor coding. *Science 361:eaat6904*. [doi:10.1126/science.aat6904](https://doi.org/10.1126/science.aat6904), PMID 30213885. [mouse; full text]
- **S05** Bolding KA, Franks KM (2017). Complementary codes for odor identity and intensity in olfactory cortex. *Elife 6:e22630*. [doi:10.7554/elife.22630](https://doi.org/10.7554/elife.22630), PMID 28379135. [mouse; full text]
- **S10** Bolding KA, Nagappan S, Han BX et al. (2020). Recurrent circuitry is required to stabilize piriform cortex odor representations across brain states. *Elife 9:e53125*. [doi:10.7554/elife.53125](https://doi.org/10.7554/elife.53125), PMID 32662420. [mouse; full text]
- **S13** Schoonover CE, Ohashi SN, Axel R et al. (2021). Representational drift in primary olfactory cortex. *Nature 594:541-546*. [doi:10.1038/s41586-021-03628-7](https://doi.org/10.1038/s41586-021-03628-7), PMID 34108681. [mouse; full text]

## 11. Plasticity, learning and neuromodulation

Long-term potentiation, learning-related change and acetylcholine.

- **S07** Hasselmo ME, Bower JM (1992). Cholinergic suppression specific to intrinsic not afferent fiber synapses in rat piriform (olfactory) cortex. *J Neurophysiol 67:1222-1229*. [doi:10.1152/jn.1992.67.5.1222](https://doi.org/10.1152/jn.1992.67.5.1222), PMID 1597708. [rat; full text]
- **S08** Hasselmo ME, Barkai E (1995). Cholinergic modulation of activity-dependent synaptic plasticity in the piriform cortex and associative memory function in a network biophysical simulation. *J Neurosci 15:6592-6604*. [doi:10.1523/jneurosci.15-10-06592.1995](https://doi.org/10.1523/jneurosci.15-10-06592.1995), PMID 7472421. [rat; full text]
- **S09** Poo C, Isaacson JS (2007). An early critical period for long-term plasticity and structural modification of sensory synapses in olfactory cortex. *J Neurosci 27:7553-7558*. [doi:10.1523/jneurosci.1786-07.2007](https://doi.org/10.1523/jneurosci.1786-07.2007), PMID 17626216. [rat; full text]
- **S11** Saar D, Grossman Y, Barkai E (1999). Reduced synaptic facilitation between pyramidal neurons in the piriform cortex after odor learning. *J Neurosci 19:8616-8622*. [doi:10.1523/jneurosci.19-19-08616.1999](https://doi.org/10.1523/jneurosci.19-19-08616.1999), PMID 10493761. [rat; full text]
- **S12** Lepousez G, Nissant A, Bryant AK et al. (2014). Olfactory learning promotes input-specific synaptic plasticity in adult-born neurons. *Proc Natl Acad Sci U S A 111:13984-13989*. [doi:10.1073/pnas.1404991111](https://doi.org/10.1073/pnas.1404991111), PMID 25189772. [mouse; full text]

## 12. Sleep, sharp waves and oscillations

Slow-wave sleep, replay, sharp waves and gamma rhythms.

- **S01** Manabe H, Kusumoto-Yoshida I, Ota M et al. (2011). Olfactory cortex generates synchronized top-down inputs to the olfactory bulb during slow-wave sleep. *J Neurosci 31:8123-8133*. [doi:10.1523/jneurosci.6578-10.2011](https://doi.org/10.1523/jneurosci.6578-10.2011), PMID 21632934. [rat; full text]
- **S02** Katori K, Manabe H, Nakashima A et al. (2018). Sharp wave-associated activity patterns of cortical neurons in the mouse piriform cortex. *Eur J Neurosci 48:3246-3254*. [doi:10.1111/ejn.14099](https://doi.org/10.1111/ejn.14099), PMID 30075483. [mouse; full text]
- **S03** Barnes DC, Wilson DA (2014). Sleep and olfactory cortical plasticity. *Front Behav Neurosci 8:134*. [doi:10.3389/fnbeh.2014.00134](https://doi.org/10.3389/fnbeh.2014.00134), PMID 24795585. [review; full text]
- **S06** Gonzalez J, Torterolo P, Tort ABL (2023). Mechanisms and functions of respiration-driven gamma oscillations in the primary olfactory cortex. *Elife 12:e83044*. [doi:10.7554/elife.83044](https://doi.org/10.7554/elife.83044), PMID 36806332. [mouse; full text]
- **S14** Manabe H, Mori K (2013). Sniff rhythm-paced fast and slow gamma-oscillations in the olfactory bulb: relation to tufted and mitral cells and behavioral states. *J Neurophysiol 110:1593-1599*. [doi:10.1152/jn.00379.2013](https://doi.org/10.1152/jn.00379.2013), PMID 23864376. [rat; full text]
- **S15** Barnes DC, Wilson DA (2014). Slow-wave sleep-imposed replay modulates both strength and precision of memory. *J Neurosci 34:5134-5142*. [doi:10.1523/jneurosci.5274-13.2014](https://doi.org/10.1523/jneurosci.5274-13.2014), PMID 24719093. [rat; full text]

## 13. Computational papers

Model descriptions cited directly as papers. The matching code, where archived, is in the next section.

- **G35** Li G, Cleland TA (2013). A two-layer biophysical model of cholinergic neuromodulation in olfactory bulb. *J Neurosci 33:3037-3058*. [doi:10.1523/jneurosci.2831-12.2013](https://doi.org/10.1523/jneurosci.2831-12.2013), PMID 23407960. [model; full text]
- **G37** Li G, Cleland TA (2017). A coupled-oscillator model of olfactory bulb gamma oscillations. *PLoS Comput Biol 13:e1005760*. [doi:10.1371/journal.pcbi.1005760](https://doi.org/10.1371/journal.pcbi.1005760), PMID 29140973. [model; full text]
- **M10** Stern M, Bolding KA, Abbott LF et al. (2018). A transformation from temporal to ensemble coding in a model of piriform cortex. *Elife 7:e34831*. [doi:10.7554/elife.34831](https://doi.org/10.7554/elife.34831), PMID 29595470. [model; full text]

## 14. ModelDB archives

Code archives, not experimental evidence. The commit is the version of the `ModelDBRepository` GitHub copy inspected on 31 December 2026. None of the models has been run.

### Bulb network models

- **M03** [ModelDB 149739](https://modeldb.science/149739), [code](https://github.com/ModelDBRepository/149739) at `2b34bd8`, NEURON, MATLAB. Paper: Li G, Cleland TA (2013). A two-layer biophysical model of cholinergic neuromodulation in olfactory bulb. [doi:10.1523/JNEUROSCI.2831-12.2013](https://doi.org/10.1523/JNEUROSCI.2831-12.2013).
- **M04** [ModelDB 151681](https://modeldb.science/151681), [code](https://github.com/ModelDBRepository/151681) at `c7f8e19`, NEURON, Python. Paper: Migliore M, Cavarretta F, Hines ML, Shepherd GM (2014). Distributed organization of a brain microcircuit analyzed by three-dimensional modeling: the olfactory bulb. [doi:10.3389/fncom.2014.00050](https://doi.org/10.3389/fncom.2014.00050).
- **M05** [ModelDB 2730](https://modeldb.science/2730), [code](https://github.com/ModelDBRepository/2730) at `11bfbc6`, NEURON. Paper: Davison AP, Feng J, Brown D (2003). Dendrodendritic inhibition and simulated odor responses in a detailed olfactory bulb network model. [doi:10.1152/jn.00623.2002](https://doi.org/10.1152/jn.00623.2002).
- **M06** [ModelDB 97263](https://modeldb.science/97263), [code](https://github.com/ModelDBRepository/97263) at `c665af7`, NEURON. Paper: Migliore M, Shepherd GM (2008). Dendritic action potentials connect distributed dendrodendritic microcircuits. [doi:10.1007/s10827-007-0051-9](https://doi.org/10.1007/s10827-007-0051-9).
- **M11** [ModelDB 185014](https://modeldb.science/185014), [code](https://github.com/ModelDBRepository/185014) at `9a8c9be`, Brian, Python. Paper: David F, Courtiol E, Buonviso N, Fourcaud-Trocmé N (2015). Competing Mechanisms of Gamma and Beta Oscillations in the Olfactory Bulb Based on Multimodal Inhibition of Mitral Cells Over a Respiratory Cycle. [doi:10.1523/ENEURO.0018-15.2015](https://doi.org/10.1523/ENEURO.0018-15.2015).
- **M12** [ModelDB 185464](https://modeldb.science/185464), [code](https://github.com/ModelDBRepository/185464) at `bb38ab4`, MATLAB. Paper: Osinski BL, Kay LM (2016). Granule cell excitability regulates gamma and beta oscillations in a model of the olfactory bulb dendrodendritic microcircuit. [doi:10.1152/jn.00988.2015](https://doi.org/10.1152/jn.00988.2015).
- **M15** [ModelDB 261864](https://modeldb.science/261864), [code](https://github.com/ModelDBRepository/261864) at `b8942b2`, Python 2.7. Paper: Imam N, Cleland TA (2020). Rapid online learning and robust recall in a neuromorphic olfactory circuit. [doi:10.1038/s42256-020-0159-4](https://doi.org/10.1038/s42256-020-0159-4).
- **M16** [ModelDB 91387](https://modeldb.science/91387), [code](https://github.com/ModelDBRepository/91387) at `cc2a61f`, C/C++. Paper: Bathellier B, Lagier S, Faure P, Lledo PM (2006). Circuit properties generating gamma oscillations in a network model of the olfactory bulb. [doi:10.1152/jn.01141.2005](https://doi.org/10.1152/jn.01141.2005); Lagier S, Panzanelli P, Russo RE, Nissant A, Bathellier B, Sassoè-Pognetto M, Fritschy JM, Lledo PM (2007). GABAergic inhibition at dendrodendritic synapses tunes gamma oscillations in the olfactory bulb. [doi:10.1073/pnas.0701846104](https://doi.org/10.1073/pnas.0701846104). A corrigendum exists: [doi:10.1152/jn.00320.2006](https://doi.org/10.1152/jn.00320.2006).

### Bulb single-cell models

- **M02** [ModelDB 240364](https://modeldb.science/240364), [code](https://github.com/ModelDBRepository/240364) at `c5a1f6c`, MATLAB, C, XPPAUT. Paper: Viertel R, Borisyuk A (2019). A Computational model of the mammalian external tufted cell. [doi:10.1016/j.jtbi.2018.10.003](https://doi.org/10.1016/j.jtbi.2018.10.003).
- **M08** [ModelDB 267013](https://modeldb.science/267013), [code](https://github.com/ModelDBRepository/267013) at `5cc268c`, NEURON, Python. Paper: Jones S, Zylberberg J, Schoppa N (2020). Cellular and Synaptic Mechanisms That Differentiate Mitral Cells and Superficial Tufted Cells Into Parallel Output Channels in the Olfactory Bulb. [doi:10.3389/fncel.2020.614377](https://doi.org/10.3389/fncel.2020.614377). The README says the mechanism (`.mod`) files must be downloaded separately from the Bhalla & Bower (1993) entry.
- **M17** [ModelDB 64296](https://modeldb.science/64296), [code](https://github.com/ModelDBRepository/64296) at `46c0197`, NEURON. Paper: Rubin DB, Cleland TA (2006). Dynamical mechanisms of odor processing in olfactory bulb mitral cells. [doi:10.1152/jn.00264.2006](https://doi.org/10.1152/jn.00264.2006).

### Bulb and piriform together

- **M01** [ModelDB 146813](https://modeldb.science/146813), [code](https://github.com/ModelDBRepository/146813) at `32c78f2`, MATLAB. Paper: de Almeida L, Idiart M, Linster C (2013). A model of cholinergic modulation in olfactory bulb and piriform cortex. [doi:10.1152/jn.00577.2012](https://doi.org/10.1152/jn.00577.2012); Devore S, de Almeida L, Linster C (2014). Distinct roles of bulbar muscarinic and nicotinic receptors in olfactory discrimination learning. [doi:10.1523/JNEUROSCI.1499-14.2014](https://doi.org/10.1523/JNEUROSCI.1499-14.2014).
- **M14** [ModelDB 247188](https://modeldb.science/247188), [code](https://github.com/ModelDBRepository/247188) at `4078631`, MATLAB. Paper: Adams W, Graham JN, Han X, Riecke H (2019). Top-down inputs drive neuronal network rewiring and context-enhanced sensory processing in olfaction. [doi:10.1371/journal.pcbi.1006611](https://doi.org/10.1371/journal.pcbi.1006611).

### Piriform network models

- **M07** [ModelDB 266902](https://modeldb.science/266902), [code](https://github.com/ModelDBRepository/266902) at `84988c2`, Fortran. Paper: Traub RD, Tu Y, Whittington MA (2021). Cell assembly formation and structure in a piriform cortex model. [doi:10.1515/revneuro-2021-0056](https://doi.org/10.1515/revneuro-2021-0056).
- **M09** [ModelDB 267280](https://modeldb.science/267280), [code](https://github.com/ModelDBRepository/267280) at `74e0da4`, Fortran. ModelDB lists no paper for this entry.
- **M13** [ModelDB 143446](https://modeldb.science/143446), [code](https://github.com/ModelDBRepository/143446) at `3d39a3c`, GENESIS. Paper: Wilson M, Bower JM (1992). Cortical oscillations and temporal interactions in a computer simulation of piriform cortex. [doi:10.1152/jn.1992.67.4.981](https://doi.org/10.1152/jn.1992.67.4.981). The repository holds only a readme and a screenshot; the model itself ships with GENESIS 2.3 under `Scripts/piriform`.

### Downstream of piriform

- **M18** [ModelDB 181032](https://modeldb.science/181032), [code](https://github.com/ModelDBRepository/181032) at `3415a46`, Brian, Python. Paper: Trieu BH, Kramár EA, Cox CD, Jia Y, Wang W, Gall CM, Lynch G (2015). Pronounced differences in signal processing and synaptic plasticity between piriform-hippocampal network stages: a prominent role for adenosine. [doi:10.1113/JP270398](https://doi.org/10.1113/JP270398).

## 15. Datasets

- **D01** [Allen Brain Cell Atlas](https://alleninstitute.github.io/abc_atlas_access/). Paper: Yao Z, van Velthoven CTJ, Kunst M et al. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. *Nature 624:317-332*. [doi:10.1038/s41586-023-06812-z](https://doi.org/10.1038/s41586-023-06812-z), PMID 38092916. [mouse; not searched]
- **D02** [CRCNS pcx-1](https://crcns.org/data-sets/pcx/pcx-1), simultaneous bulb and piriform recordings by Bolding and Franks. Source data for `S04` and re-analysed in `S06`. The page was reachable; the data were not downloaded.

## 16. Supporting papers without an atlas ID

Cited inline in the Markdown reference. They should receive IDs when the content moves into the app's data files.

- Klenoff JR, Greer CA (1998). Postnatal development of olfactory receptor cell axonal arbors. *J Comp Neurol 390:256-267*. [PMID 9453669](https://pubmed.ncbi.nlm.nih.gov/9453669/). [rat; full text; cited beside `G23`]
- Barkai E, Saar D (2001). Cellular correlates of olfactory learning in the rat piriform cortex. *Rev Neurosci 12:111-120*. [doi:10.1515/revneuro.2001.12.2.111](https://doi.org/10.1515/revneuro.2001.12.2.111), PMID 11392453. [review; full text; cited beside `S11`]
- Haberly LB (2001). Parallel-distributed processing in olfactory cortex: new insights from morphological and physiological analysis of neuronal circuitry. *Chem Senses 26:551-576*. [doi:10.1093/chemse/26.5.551](https://doi.org/10.1093/chemse/26.5.551), PMID 11418502. [review; bibliographic record only; cited in section 4.1]
- Sethupathy P, Rubin DB, Li G et al. (2013). A model of electrophysiological heterogeneity in periglomerular cells. *Front Comput Neurosci 7:49*. [doi:10.3389/fncom.2013.00049](https://doi.org/10.3389/fncom.2013.00049), PMID 23637658. [not tagged; bibliographic record only; cited in section 9]
- Vaaga CE (2017). Doctoral thesis, Oregon Health & Science University. [Record](https://digitalcollections.ohsu.edu/record/7646). [mouse; full text; contains the work published as `G20` and `G33`]
