import re
p='sayana_book/en/M1_S173.md'
t=open(p).read()
def R(old,new,count=1):
    global t
    assert old in t, old
    t=t.replace(old,new,count)
R("so (⟦तथा⟧) ⟦गायत्युद्गाता⟧, the ⟦उद्गाता⟧ sings.","so (⟦तथा⟧) ⟦गायत्युद्गाता⟧, the one named in its second part sings.")
R("⟦तद्वच्छस्त्रं⟧, the ⟦शस्त्रं⟧ possessing that.","⟦तद्वच्छस्त्रं⟧, that which possesses it.")
R("⟦दिव्यं⟧, ⟦दिवि भवम्⟧, who is in ⟦दिवि⟧; ⟦इन्द्रं⟧, you;","⟦दिव्यं⟧, ⟦दिवि भवमिन्द्रं⟧, Indra, who is in ⟦दिवि⟧, ⟦त्वाम्⟧, you;")
R("⟦वृषभिः⟧: ⟦वर्षकैः⟧, with rainers, ⟦हविष्प्रदातृभिः⟧, givers of oblations, ⟦अध्वर्य्वादिभिः⟧, those beginning with the first named in that word; being distinguished (⟦विशिष्टः सन्⟧) by them, ⟦अर्चत्⟧: ⟦अर्चयति⟧, he worships, ⟦इन्द्रम्⟧.",
  "⟦वृषभिः⟧: ⟦वर्षकैर्हविष्प्रदातृभिः⟧, with rainers, givers of oblations, ⟦अध्वर्य्वादिभिर्विशिष्टः⟧, distinguished by those beginning with the first named in that word, being so (⟦सन्⟧); ⟦अर्चत्⟧: ⟦अर्चयतीन्द्रम्⟧, he worships Indra.")
R("⟦वृषा⟧, this ⟦इन्द्रः⟧, the rainer (⟦वर्षिता⟧) of fruit, is worshipped (⟦अर्च्यते⟧) by those beginning with the first named in ⟦अध्वर्य्वादिभिः⟧ who have the mark stated (⟦उक्तलक्षणैः⟧).",
  "⟦वृषा⟧, ⟦वर्षितायमिन्द्रः⟧, this Indra, the rainer of fruit (⟦फलस्य⟧), ⟦उक्तलक्षणैरध्वर्य्वादिभिरर्च्यते⟧, is worshipped by those beginning with the first named in that word, who have the mark stated.")
R("as a ⟦मृगः⟧ afflicted","as a ⟦मृगः⟧ afflicted") if False else None
R("(⟦शीघ्रम्⟧) exerts himself, so also this Indra.","exerts himself: ⟦शीघ्रमुद्युङ्क्ते⟧; so ⟦तथायमिन्द्रोऽपि⟧, so also this Indra.")
R("quickly exerts himself: ","exerts himself: ") if "quickly exerts himself: " in t else None
R("Since it is so, therefore ⟦अर्चति⟧, he worships.","⟦यस्मादेवं तस्मादर्चति⟧: since it is so, therefore he worships.")
R("and connected with ⟦पृथिव्याः⟧, the earth (⟦भूम्याः⟧);","and connected with ⟦पृथिव्याः⟧, ⟦भूम्याश्च⟧, and with the earth;")
R("the earthly oblation (⟦पार्थिवं हविः⟧) ⟦भरत्⟧.","⟦पार्थिवं हविर्भरत्⟧, he brings the earthly oblation.")
R("⟦नयमानः⟧, ⟦नयन्⟧, leading, for ⟦इन्द्राय⟧, a load of oblation","⟦नयमानः⟧, ⟦नयन्निन्द्राय⟧, leading for Indra, a load of oblation")
R("⟦दूतो न⟧: ⟦वार्ताहरो दूत इव⟧, like a ⟦दूतः⟧, a bearer of news. ⟦रोदसी⟧: ⟦रोदस्योः⟧, of the two, ⟦द्यावापृथिव्योः⟧, heaven and earth; ⟦अन्तः⟧, ⟦मध्ये⟧, in the middle, ⟦रोदस्योरन्तरा⟧, between the two ⟦रोदस्योः⟧;",
  "⟦दूतो⟧ ⟦न⟧: ⟦वार्ताहरो दूत इव⟧, a bearer of news, like a ⟦दूत⟧. ⟦रोदसी⟧: ⟦रोदस्योर्द्यवापृथिव्योः⟧, of the two, heaven and earth; ⟦अन्तः⟧, ⟦मध्ये⟧, in the middle, ⟦रोदस्योरन्तरा⟧, between the two;")
R("he wanders around (⟦परिभ्रमति⟧), this is the meaning.","⟦परिभ्रमतीत्यर्थः⟧, he wanders around, this is the meaning.")
R("⟦देवानात्मन इच्छन्तः⟧","⟦देवानात्मन इच्छन्तो⟧")
R("or (⟦वा⟧) ⟦शत्रूपक्षयणबलो⟧, one whose strength is the ⟦उपक्षयण⟧ of enemies.","or (⟦वा⟧) ⟦शत्रूपक्षयणबलो⟧, one whose strength is the diminishing of enemies.")
R("⟦बलवान्⟧, strong, or (⟦वा⟧) ⟦अन्नवान्⟧, possessing food.","⟦बलवानन्नवान्⟧, strong, or (⟦वा⟧) possessing food.")
R("From ⟦अञ्चतेः⟧ preceded by ⟦प्रति⟧, ending in ⟦क्विन्⟧, from that","⟦प्रतिपूर्वादञ्चतेः⟧, from the root preceded by ⟦प्रति⟧; ⟦क्विनन्तात्⟧, from that ending in ⟦क्विन⟧, from that")
R("⟦विभक्तिरुदात्ता⟧, the ⟦विभक्तिः⟧ is ⟦उदात्ता⟧.","⟦विभक्तिरुदात्ता⟧: the ⟦विभक्ति⟧ is ⟦उदात्त⟧.")
R("⟦वृषाणः⟧, ⟦वर्षितारः⟧, rainers,","⟦वृषाणो⟧ ⟦वर्षितारो⟧, rainers,")
R("Because of smallness (⟦अल्पत्वात्⟧) for the going about (⟦संचारायाल्पत्वात्⟧) of Indra","⟦संचारायाल्पत्वात्⟧, because of smallness for the going about of Indra")
R("Because the greatness of the maker is greater even than what has been made, ⟦इति भावः⟧, so is the intention.","Because the greatness of the maker is greater even than what has been made: ⟦अधिकत्वादिति भावः⟧, so is the intention.")
R("⟦वृजनं न⟧ is ⟦वृजनमिव⟧, like ⟦वृजनम्⟧.","⟦वृजनं न⟧ is ⟦वृजनमिव⟧, like a ⟦वृजनं⟧.")
R("⟦ईषदुपशेते⟧, that which lies a little (⟦उपशेते⟧), thus (⟦इति⟧) ⟦ओपशं⟧: ⟦शृङ्गं⟧, a horn; ⟦तद्वृषभ इव⟧, like a ⟦वृषभः⟧, that **NOTE**{What completes the comparison in ⟦शृङ्गं तद्वृषभ इव⟧: what does the ⟦वृषभः⟧ do with the horn?}.",
  "⟦ईषदुपशेते⟧, that which lies a little, thus ⟦इत्योपशं⟧: ⟦शृङ्गं⟧, a horn; ⟦तद्वृषभ इव⟧, like a ⟦वृषभ⟧, that **NOTE**{What completes the comparison in ⟦शृङ्गं तद्वृषभ इव⟧: what does the bull do with the horn?}.")
R("called ⟦क्षिति⟧ and ⟦अन्तरिक्ष⟧ (⟦क्षित्यन्तरिक्षाख्यं⟧)","called ⟦क्षित्यन्तरिक्षाख्यं⟧")
R("⟦छान्दसः शपो लुक्⟧, ⟦छान्दसः⟧ is the ⟦लुक्⟧ of ⟦शपः⟧.","⟦छान्दसः शपो लुक्⟧: ⟦छान्दसः⟧ is the ⟦लुक्⟧ of ⟦शपो⟧.")
R("being the highest path of the ⟦सुकृतिनाम्⟧.","being the highest path of those of good deeds.")
R("⟦समानप्रीतयः⟧, of equal pleasure","⟦समानप्रीतयो⟧, of equal pleasure")
R("those joined with equal pleasure (⟦समानप्रीतियुक्ताः⟧), the ⟦ऋत्विजः⟧ who have become your men (⟦तव मनुष्यभूता⟧), the people who have become sacrificers (⟦यजमानभूताः प्रजाः⟧), in ⟦समत्सु⟧, in the places of gladdening together (⟦सहमादनस्थानेषु⟧), in the sacrifices (⟦यागेषु⟧), you alone (⟦त्वामेव⟧), distinguished by the mark stated (⟦उक्तलक्षणविशिष्टं⟧), to worship",
  "those (⟦ते⟧) joined with equal pleasure, yours (⟦समानप्रीतियुक्तास्तव⟧), the ⟦ऋत्विजो⟧ who have become men (⟦मनुष्यभूता⟧), the people who have become sacrificers (⟦यजमानभूताः प्रजाः⟧), in ⟦समत्सु⟧, in the places of gladdening together (⟦सहमादनस्थानेषु⟧), in the sacrifices, you alone, distinguished by the mark stated (⟦यागेषूक्तलक्षणविशिष्टं त्वामेव⟧), to worship")
R("in ⟦उदकसमुद्रवणापादानभूतेऽन्तरिक्षे⟧, in ⟦अन्तरिक्षे⟧ which has become the ⟦अपादान⟧ of the ⟦समुद्रवण⟧ of water (⟦उदक⟧);","⟦उदकसमुद्रवणापादानभूतेऽन्तरिक्षे⟧, in the one that has become the point of departure of the ⟦समुद्रवण⟧ of water (⟦उदक⟧);")
R("As men become ⟦शोभनाभीष्टा⟧ by praises (⟦स्तुतिभिः⟧), like that","⟦स्तुतिभिर्यथा⟧: as men become ⟦शोभनाभीष्टा⟧ by praises, like that") 
R("⟦नेतृणां मध्ये⟧","⟦नेतॄणां मध्ये⟧")
R("like that (⟦तद्वत्⟧) we also, ⟦इन्द्रं⟧, with ⟦शंसैः⟧,","⟦तद्वद्वयमपीन्द्रं⟧, like that we also, Indra, with ⟦शंसैः⟧,")
R("⟦मित्रेच्छवः⟧","⟦मित्रेच्छवो⟧")
R("कामयमानाः⟧, wishing","कामयमाना⟧, wishing")
R("⟦शिक्षतिर्दानकर्मा⟧: ⟦शिक्षतिः⟧ has giving as its action.","⟦शिक्षतिर्दानकर्मा⟧: it has giving as its action.")
R("But (⟦तु⟧) someone","But someone") if False else None
R("⟦जुहुराणश्चित्⟧: but (⟦तु⟧) someone (⟦कश्चित्⟧) of crooked gait (⟦कुटिलगतिः⟧);","⟦जुहुराणश्चित्⟧: ⟦कुटिलगतिस्तु कश्चित्⟧, but someone of crooked gait;")
R("some man (⟦कश्चित् पुमान्⟧) ⟦इन्द्रमभिगच्छतीति⟧, goes to Indra, thus.","some ⟦कश्चित्⟧ man, ⟦पुमानिन्द्रमभिगच्छतीति⟧, goes to Indra, thus.")
R("or (⟦वा⟧) a man who seeks fruit (⟦फलार्थिनं पुरुषम्⟧);","⟦फलार्थिनं वा पुरुषम्⟧, or a man who seeks fruit;")
R("Therefore (⟦तस्मात्⟧) one who does not know the path of sacrifice (⟦यज्ञमार्गमजानानो⟧), crooked","⟦तस्माद्यज्ञमार्गमजानानो⟧: therefore one who does not know the path of sacrifice, crooked")
R("⟦वज्रः⟧ ⟦अस्ति⟧ ⟦ते⟧.","⟦वज्रोऽस्ति⟧, the ⟦वज्र⟧ is, yours (⟦ते⟧).")
R("of the ⟦मरुताम्⟧. ⟦यस्य⟧","of the ⟦मरुतां⟧. ⟦यस्य⟧")
R("⟦मरुतः⟧; ⟦वन्दते⟧","⟦मरुतो⟧; ⟦वन्दते⟧")
open(p,'w').write(t)
