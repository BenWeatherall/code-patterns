# Code Archeology Report

**Target:** `D:\Code\code-patterns\src`

## AST Structure (Method Shapes)

No shared structural patterns found.


## Dataclass Field Shapes

No shared field shapes found.

## Signature Clustering (Duck-Typed Plugins)

No shared signatures across files.

## Inheritance Graph (Hub Base Classes)

No inheritance relationships found.

## Boilerplate (Jaccard Similarity)

No high-similarity file pairs found.

## Snippet Clones

### BEHAVIORAL

### Fingerprint 1223662552265639295 [BEHAVIORAL]

Preview: `from code_patterns . reporter import`

- `code_patterns/__init__.py` (lines 9-9)
- `code_patterns/cli.py` (lines 7-7)
### Fingerprint 203911867728413749 [BEHAVIORAL]

Preview: `tuple [ str , .`

- `code_patterns/detectors/ast_structure.py` (lines 49-49)
- `code_patterns/detectors/ast_structure.py` (lines 66-66)
- `code_patterns/detectors/ast_structure.py` (lines 67-67)
- `code_patterns/detectors/signature_clustering.py` (lines 18-18)
- `code_patterns/models.py` (lines 18-18)
- `code_patterns/models.py` (lines 26-26)
- `code_patterns/models.py` (lines 46-46)
- `code_patterns/models.py` (lines 47-47)
### Fingerprint 119660341919247743 [BEHAVIORAL]

Preview: `str , . . .`

- `code_patterns/detectors/ast_structure.py` (lines 49-49)
- `code_patterns/detectors/ast_structure.py` (lines 66-66)
- `code_patterns/detectors/ast_structure.py` (lines 67-67)
- `code_patterns/detectors/signature_clustering.py` (lines 18-18)
- `code_patterns/models.py` (lines 18-18)
- `code_patterns/models.py` (lines 26-26)
- `code_patterns/models.py` (lines 46-46)
- `code_patterns/models.py` (lines 47-47)
### Fingerprint 629736348471365213 [BEHAVIORAL]

Preview: `, . . . ]`

- `code_patterns/detectors/signature_clustering.py` (lines 18-18)
- `code_patterns/models.py` (lines 18-18)
- `code_patterns/models.py` (lines 19-19)
- `code_patterns/models.py` (lines 26-26)
- `code_patterns/models.py` (lines 27-27)
- `code_patterns/models.py` (lines 37-37)
- `code_patterns/models.py` (lines 38-38)
- `code_patterns/models.py` (lines 47-47)
- `code_patterns/models.py` (lines 54-54)
- `code_patterns/models.py` (lines 69-69)
- `code_patterns/models.py` (lines 85-85)
- `code_patterns/models.py` (lines 93-93)
### Fingerprint 380148015172516050 [BEHAVIORAL]

Preview: `[ tuple [ str ,`

- `code_patterns/detectors/ast_structure.py` (lines 66-66)
- `code_patterns/detectors/ast_structure.py` (lines 67-67)
- `code_patterns/detectors/signature_clustering.py` (lines 18-18)
- `code_patterns/detectors/snippet_clones.py` (lines 27-27)
- `code_patterns/detectors/snippet_clones.py` (lines 29-29)
- `code_patterns/detectors/snippet_clones.py` (lines 89-89)
- `code_patterns/detectors/snippet_clones.py` (lines 156-156)
- `code_patterns/detectors/snippet_clones.py` (lines 157-157)
- `code_patterns/models.py` (lines 93-93)
- `code_patterns/reporter.py` (lines 71-71)
### Fingerprint 511323034809546610 [BEHAVIORAL]

Preview: `code_patterns . detectors import (`

- `code_patterns/__init__.py` (lines 3-3)
- `code_patterns/reporter.py` (lines 6-6)
### Fingerprint 534208498688800391 [BEHAVIORAL]

Preview: `( analyze_ast_structure , analyze_boilerplate ,`

- `code_patterns/__init__.py` (lines 3-5)
- `code_patterns/reporter.py` (lines 6-8)
### Fingerprint 241214185399788089 [BEHAVIORAL]

Preview: `analyze_ast_structure , analyze_boilerplate , analyze_inheritance`

- `code_patterns/__init__.py` (lines 4-6)
- `code_patterns/reporter.py` (lines 7-9)
### Fingerprint 9767003326293631 [BEHAVIORAL]

Preview: `, analyze_inheritance , analyze_signatures ,`

- `code_patterns/__init__.py` (lines 5-7)
- `code_patterns/reporter.py` (lines 8-10)
### Fingerprint 319546165345452936 [BEHAVIORAL]

Preview: `from code_patterns . models import`

- `code_patterns/detectors/ast_structure.py` (lines 10-10)
- `code_patterns/detectors/boilerplate.py` (lines 5-5)
- `code_patterns/detectors/inheritance_graph.py` (lines 8-8)
- `code_patterns/detectors/signature_clustering.py` (lines 7-7)
- `code_patterns/reporter.py` (lines 13-13)
### Fingerprint 1334374099560515757 [BEHAVIORAL]

Preview: `: bool = False ,`

- `code_patterns/detectors/snippet_clones.py` (lines 144-144)
- `code_patterns/reporter.py` (lines 31-31)
- `code_patterns/reporter.py` (lines 83-83)
### Fingerprint 1064468557541718826 [BEHAVIORAL]

Preview: `, exclude_strings : bool =`

- `code_patterns/detectors/snippet_clones.py` (lines 144-145)
- `code_patterns/reporter.py` (lines 31-32)
- `code_patterns/reporter.py` (lines 83-84)
### Fingerprint 531275995534307646 [BEHAVIORAL]

Preview: `= False , ) -`

- `code_patterns/detectors/snippet_clones.py` (lines 145-146)
- `code_patterns/reporter.py` (lines 32-33)
- `code_patterns/reporter.py` (lines 84-85)
### Fingerprint 241842035850761356 [BEHAVIORAL]

Preview: `False , ) - >`

- `code_patterns/detectors/snippet_clones.py` (lines 145-146)
- `code_patterns/reporter.py` (lines 32-33)
- `code_patterns/reporter.py` (lines 84-85)
### Fingerprint 271838615020735842 [BEHAVIORAL]

Preview: `) - > list [`

- `code_patterns/detectors/snippet_clones.py` (lines 27-27)
- `code_patterns/detectors/snippet_clones.py` (lines 47-47)
- `code_patterns/detectors/snippet_clones.py` (lines 60-60)
- `code_patterns/detectors/snippet_clones.py` (lines 120-120)
- `code_patterns/reporter.py` (lines 33-33)
### Fingerprint 842102436326033272 [BEHAVIORAL]

Preview: `: list [ tuple [`

- `code_patterns/detectors/snippet_clones.py` (lines 70-70)
- `code_patterns/detectors/snippet_clones.py` (lines 119-119)
- `code_patterns/reporter.py` (lines 71-71)
### Fingerprint 772684536420490104 [BEHAVIORAL]

Preview: `str ] ] ] =`

- `code_patterns/detectors/ast_structure.py` (lines 66-66)
- `code_patterns/detectors/ast_structure.py` (lines 67-67)
- `code_patterns/detectors/snippet_clones.py` (lines 157-157)
- `code_patterns/reporter.py` (lines 71-71)
### Fingerprint 249872860106838700 [BEHAVIORAL]

Preview: `, ) - > str`

- `code_patterns/detectors/snippet_clones.py` (lines 91-92)
- `code_patterns/reporter.py` (lines 84-85)
### Fingerprint 334818673965818625 [BEHAVIORAL]

Preview: `Path from code_patterns . models`

- `code_patterns/detectors/ast_structure.py` (lines 8-10)
- `code_patterns/detectors/boilerplate.py` (lines 3-5)
- `code_patterns/detectors/signature_clustering.py` (lines 5-7)
### Fingerprint 1430669136562320188 [BEHAVIORAL]

Preview: `: Path ) - >`

- `code_patterns/detectors/ast_structure.py` (lines 58-58)
- `code_patterns/detectors/inheritance_graph.py` (lines 27-27)
- `code_patterns/detectors/signature_clustering.py` (lines 10-10)
### Fingerprint 1146807462571170496 [BEHAVIORAL]

Preview: `, list [ tuple [`

- `code_patterns/detectors/ast_structure.py` (lines 66-66)
- `code_patterns/detectors/ast_structure.py` (lines 67-67)
- `code_patterns/detectors/snippet_clones.py` (lines 156-156)
### Fingerprint 765623620046071999 [BEHAVIORAL]

Preview: `= defaultdict ( list )`

- `code_patterns/detectors/ast_structure.py` (lines 66-66)
- `code_patterns/detectors/ast_structure.py` (lines 67-67)
- `code_patterns/detectors/signature_clustering.py` (lines 18-18)
### Fingerprint 503723702145555347 [BEHAVIORAL]

Preview: `list ) for path in`

- `code_patterns/detectors/ast_structure.py` (lines 67-69)
- `code_patterns/detectors/signature_clustering.py` (lines 18-20)
### Fingerprint 1280423960477497299 [BEHAVIORAL]

Preview: `) for path in directory`

- `code_patterns/detectors/ast_structure.py` (lines 67-69)
- `code_patterns/detectors/inheritance_graph.py` (lines 36-38)
- `code_patterns/detectors/signature_clustering.py` (lines 18-20)
### Fingerprint 107374618866578521 [BEHAVIORAL]

Preview: `directory . rglob ( "`

- `code_patterns/detectors/ast_structure.py` (lines 69-69)
- `code_patterns/detectors/boilerplate.py` (lines 35-35)
- `code_patterns/detectors/inheritance_graph.py` (lines 38-38)
- `code_patterns/detectors/signature_clustering.py` (lines 20-20)
- `code_patterns/detectors/snippet_clones.py` (lines 155-155)
### Fingerprint 774061256030030938 [BEHAVIORAL]

Preview: `*.py " ) : try`

- `code_patterns/detectors/ast_structure.py` (lines 69-70)
- `code_patterns/detectors/inheritance_graph.py` (lines 38-39)
- `code_patterns/detectors/signature_clustering.py` (lines 20-21)
### Fingerprint 1566617826413265885 [BEHAVIORAL]

Preview: `" ) : try :`

- `code_patterns/detectors/ast_structure.py` (lines 69-70)
- `code_patterns/detectors/inheritance_graph.py` (lines 38-39)
- `code_patterns/detectors/signature_clustering.py` (lines 20-21)
### Fingerprint 1260987376468547860 [BEHAVIORAL]

Preview: `: tree = ast .`

- `code_patterns/detectors/ast_structure.py` (lines 70-71)
- `code_patterns/detectors/inheritance_graph.py` (lines 39-40)
- `code_patterns/detectors/signature_clustering.py` (lines 21-22)
### Fingerprint 1046191357666753951 [BEHAVIORAL]

Preview: `= ast . parse (`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
### Fingerprint 916669587819929979 [BEHAVIORAL]

Preview: `( path . read_text (`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
### Fingerprint 724615005084973123 [BEHAVIORAL]

Preview: `path . read_text ( encoding`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
- `code_patterns/detectors/snippet_clones.py` (lines 161-161)
### Fingerprint 627555894824080134 [BEHAVIORAL]

Preview: `. read_text ( encoding =`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
- `code_patterns/detectors/snippet_clones.py` (lines 161-161)
### Fingerprint 472752156673057149 [BEHAVIORAL]

Preview: `read_text ( encoding = "`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
- `code_patterns/detectors/snippet_clones.py` (lines 161-161)
### Fingerprint 89903580127975496 [BEHAVIORAL]

Preview: `( encoding = " utf-8`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/boilerplate.py` (lines 19-19)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
- `code_patterns/detectors/snippet_clones.py` (lines 161-161)
### Fingerprint 1083617896042232337 [BEHAVIORAL]

Preview: `replace " ) ) except`

- `code_patterns/detectors/ast_structure.py` (lines 71-72)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-41)
- `code_patterns/detectors/signature_clustering.py` (lines 22-23)
### Fingerprint 630880423265137401 [BEHAVIORAL]

Preview: `" ) ) except SyntaxError`

- `code_patterns/detectors/ast_structure.py` (lines 71-72)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-41)
- `code_patterns/detectors/signature_clustering.py` (lines 22-23)
### Fingerprint 187870201480019107 [BEHAVIORAL]

Preview: `) except SyntaxError : continue`

- `code_patterns/detectors/ast_structure.py` (lines 71-73)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-42)
- `code_patterns/detectors/signature_clustering.py` (lines 22-24)
### Fingerprint 122948697258749739 [BEHAVIORAL]

Preview: `: continue rel_path = path`

- `code_patterns/detectors/ast_structure.py` (lines 72-74)
- `code_patterns/detectors/signature_clustering.py` (lines 23-25)
### Fingerprint 1225640634679766822 [BEHAVIORAL]

Preview: `rel_path = path . relative_to`

- `code_patterns/detectors/ast_structure.py` (lines 74-74)
- `code_patterns/detectors/signature_clustering.py` (lines 25-25)
### Fingerprint 1358742080958073058 [BEHAVIORAL]

Preview: `. relative_to ( directory )`

- `code_patterns/detectors/ast_structure.py` (lines 74-74)
- `code_patterns/detectors/signature_clustering.py` (lines 25-25)
- `code_patterns/detectors/snippet_clones.py` (lines 164-164)
### Fingerprint 402701231991695048 [BEHAVIORAL]

Preview: `( directory ) file_name =`

- `code_patterns/detectors/ast_structure.py` (lines 74-75)
- `code_patterns/detectors/signature_clustering.py` (lines 25-26)
### Fingerprint 529681779543229615 [BEHAVIORAL]

Preview: `) file_name = str (`

- `code_patterns/detectors/ast_structure.py` (lines 74-75)
- `code_patterns/detectors/signature_clustering.py` (lines 25-26)
### Fingerprint 702405252994449030 [BEHAVIORAL]

Preview: `file_name = str ( rel_path`

- `code_patterns/detectors/ast_structure.py` (lines 75-75)
- `code_patterns/detectors/signature_clustering.py` (lines 26-26)
### Fingerprint 967234031602444164 [BEHAVIORAL]

Preview: `( rel_path ) . replace`

- `code_patterns/detectors/ast_structure.py` (lines 75-75)
- `code_patterns/detectors/signature_clustering.py` (lines 26-26)
### Fingerprint 927240955494372696 [BEHAVIORAL]

Preview: `) . replace ( "`

- `code_patterns/detectors/ast_structure.py` (lines 75-75)
- `code_patterns/detectors/signature_clustering.py` (lines 26-26)
- `code_patterns/detectors/snippet_clones.py` (lines 24-24)
### Fingerprint 878061009038431249 [BEHAVIORAL]

Preview: `/ " ) for node`

- `code_patterns/detectors/ast_structure.py` (lines 75-77)
- `code_patterns/detectors/signature_clustering.py` (lines 26-28)
### Fingerprint 795294020302440196 [BEHAVIORAL]

Preview: `node in ast . walk`

- `code_patterns/detectors/ast_structure.py` (lines 77-77)
- `code_patterns/detectors/inheritance_graph.py` (lines 44-44)
- `code_patterns/detectors/signature_clustering.py` (lines 28-28)
### Fingerprint 471844716095125446 [BEHAVIORAL]

Preview: `. walk ( tree )`

- `code_patterns/detectors/ast_structure.py` (lines 77-77)
- `code_patterns/detectors/inheritance_graph.py` (lines 44-44)
- `code_patterns/detectors/signature_clustering.py` (lines 28-28)
### Fingerprint 453512588191447667 [BEHAVIORAL]

Preview: `walk ( tree ) :`

- `code_patterns/detectors/ast_structure.py` (lines 77-77)
- `code_patterns/detectors/inheritance_graph.py` (lines 44-44)
- `code_patterns/detectors/signature_clustering.py` (lines 28-28)
### Fingerprint 63260770247847153 [BEHAVIORAL]

Preview: `tree ) : if isinstance`

- `code_patterns/detectors/ast_structure.py` (lines 77-78)
- `code_patterns/detectors/inheritance_graph.py` (lines 44-45)
- `code_patterns/detectors/signature_clustering.py` (lines 28-29)
### Fingerprint 364522170565042997 [BEHAVIORAL]

Preview: `if isinstance ( node ,`

- `code_patterns/detectors/ast_structure.py` (lines 78-78)
- `code_patterns/detectors/inheritance_graph.py` (lines 17-17)
- `code_patterns/detectors/inheritance_graph.py` (lines 19-19)
- `code_patterns/detectors/inheritance_graph.py` (lines 45-45)
- `code_patterns/detectors/signature_clustering.py` (lines 29-29)
### Fingerprint 218774185089873165 [BEHAVIORAL]

Preview: `, ast . ClassDef )`

- `code_patterns/detectors/ast_structure.py` (lines 78-78)
- `code_patterns/detectors/inheritance_graph.py` (lines 45-45)
### Fingerprint 561951871813477098 [BEHAVIORAL]

Preview: `ast . ClassDef ) :`

- `code_patterns/detectors/ast_structure.py` (lines 78-78)
- `code_patterns/detectors/inheritance_graph.py` (lines 45-45)
### Fingerprint 901261579723420351 [BEHAVIORAL]

Preview: `= tuple ( sorted (`

- `code_patterns/detectors/ast_structure.py` (lines 79-80)
- `code_patterns/detectors/snippet_clones.py` (lines 198-198)
### Fingerprint 771060273738715324 [BEHAVIORAL]

Preview: `, node . name )`

- `code_patterns/detectors/ast_structure.py` (lines 87-87)
- `code_patterns/detectors/ast_structure.py` (lines 91-91)
- `code_patterns/detectors/inheritance_graph.py` (lines 49-49)
### Fingerprint 784938185084577353 [BEHAVIORAL]

Preview: `for k , v in`

- `code_patterns/detectors/ast_structure.py` (lines 95-95)
- `code_patterns/detectors/ast_structure.py` (lines 100-100)
- `code_patterns/detectors/signature_clustering.py` (lines 36-36)
### Fingerprint 1050038034152233230 [BEHAVIORAL]

Preview: `. items ( ) if`

- `code_patterns/detectors/ast_structure.py` (lines 100-101)
- `code_patterns/detectors/signature_clustering.py` (lines 36-37)
- `code_patterns/detectors/snippet_clones.py` (lines 106-106)
- `code_patterns/detectors/snippet_clones.py` (lines 107-107)
### Fingerprint 1708138031067563706 [BEHAVIORAL]

Preview: `= list ( directory .`

- `code_patterns/detectors/boilerplate.py` (lines 35-35)
- `code_patterns/detectors/snippet_clones.py` (lines 155-155)
### Fingerprint 916484341104945209 [BEHAVIORAL]

Preview: `except ( OSError , UnicodeDecodeError`

- `code_patterns/detectors/boilerplate.py` (lines 41-41)
- `code_patterns/detectors/boilerplate.py` (lines 48-48)
- `code_patterns/detectors/snippet_clones.py` (lines 162-162)
### Fingerprint 992340775437301116 [BEHAVIORAL]

Preview: `( OSError , UnicodeDecodeError )`

- `code_patterns/detectors/boilerplate.py` (lines 41-41)
- `code_patterns/detectors/snippet_clones.py` (lines 162-162)
### Fingerprint 1028531980128435574 [BEHAVIORAL]

Preview: `OSError , UnicodeDecodeError ) :`

- `code_patterns/detectors/boilerplate.py` (lines 41-41)
- `code_patterns/detectors/snippet_clones.py` (lines 162-162)
### Fingerprint 286294946152373429 [BEHAVIORAL]

Preview: `( directory ) ) .`

- `code_patterns/detectors/boilerplate.py` (lines 43-43)
- `code_patterns/detectors/boilerplate.py` (lines 50-50)
- `code_patterns/detectors/snippet_clones.py` (lines 164-164)
### Fingerprint 64681417360132520 [BEHAVIORAL]

Preview: `) ) . replace (`

- `code_patterns/detectors/boilerplate.py` (lines 43-43)
- `code_patterns/detectors/boilerplate.py` (lines 50-50)
- `code_patterns/detectors/snippet_clones.py` (lines 164-164)
### IMPORT

### Fingerprint 1325492082876839870 [IMPORT]

Preview: `import Path from code_patterns .`

- `code_patterns/cli.py` (lines 5-7)
- `code_patterns/detectors/boilerplate.py` (lines 3-5)
- `code_patterns/reporter.py` (lines 4-6)
### Fingerprint 753583051704986157 [IMPORT]

Preview: `ast from collections import defaultdict`

- `code_patterns/detectors/ast_structure.py` (lines 6-7)
- `code_patterns/detectors/signature_clustering.py` (lines 3-4)
### Fingerprint 682402297095894842 [IMPORT]

Preview: `import defaultdict from pathlib import`

- `code_patterns/detectors/ast_structure.py` (lines 7-8)
- `code_patterns/detectors/signature_clustering.py` (lines 4-5)
### Fingerprint 1184284773983871501 [IMPORT]

Preview: `defaultdict from pathlib import Path`

- `code_patterns/detectors/ast_structure.py` (lines 7-8)
- `code_patterns/detectors/signature_clustering.py` (lines 4-5)
### STRING_LITERAL

### Fingerprint 1323168100698082238 [STRING_LITERAL]

Preview: `= [ " analyze_ast_structure "`

- `code_patterns/__init__.py` (lines 11-12)
- `code_patterns/detectors/__init__.py` (lines 9-10)
### Fingerprint 827286718577437509 [STRING_LITERAL]

Preview: `" , " analyze_boilerplate "`

- `code_patterns/__init__.py` (lines 12-13)
- `code_patterns/detectors/__init__.py` (lines 10-11)
### Fingerprint 249798243261921602 [STRING_LITERAL]

Preview: `, " analyze_boilerplate " ,`

- `code_patterns/__init__.py` (lines 12-13)
- `code_patterns/detectors/__init__.py` (lines 10-11)
### Fingerprint 396670206227798446 [STRING_LITERAL]

Preview: `analyze_boilerplate " , " analyze_inheritance`

- `code_patterns/__init__.py` (lines 13-14)
- `code_patterns/detectors/__init__.py` (lines 11-12)
### Fingerprint 1699237631236937090 [STRING_LITERAL]

Preview: `" , " analyze_inheritance "`

- `code_patterns/__init__.py` (lines 13-14)
- `code_patterns/detectors/__init__.py` (lines 11-12)
### Fingerprint 1201431182616276669 [STRING_LITERAL]

Preview: `" , " analyze_signatures "`

- `code_patterns/__init__.py` (lines 14-15)
- `code_patterns/detectors/__init__.py` (lines 12-13)
### Fingerprint 319061582397465807 [STRING_LITERAL]

Preview: `, " analyze_signatures " ,`

- `code_patterns/__init__.py` (lines 14-15)
- `code_patterns/detectors/__init__.py` (lines 12-13)
### Fingerprint 3103082542453490 [STRING_LITERAL]

Preview: `" *.py " ) :`

- `code_patterns/detectors/ast_structure.py` (lines 69-69)
- `code_patterns/detectors/inheritance_graph.py` (lines 38-38)
- `code_patterns/detectors/signature_clustering.py` (lines 20-20)
### Fingerprint 80195959249629373 [STRING_LITERAL]

Preview: `" utf-8 " , errors`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/boilerplate.py` (lines 19-19)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
- `code_patterns/detectors/snippet_clones.py` (lines 161-161)
### Fingerprint 1181675010333798493 [STRING_LITERAL]

Preview: `errors = " replace "`

- `code_patterns/detectors/ast_structure.py` (lines 71-71)
- `code_patterns/detectors/boilerplate.py` (lines 19-19)
- `code_patterns/detectors/inheritance_graph.py` (lines 40-40)
- `code_patterns/detectors/signature_clustering.py` (lines 22-22)
- `code_patterns/detectors/snippet_clones.py` (lines 161-161)
### Fingerprint 405924115674189759 [STRING_LITERAL]

Preview: `replace ( " \\ "`

- `code_patterns/detectors/ast_structure.py` (lines 75-75)
- `code_patterns/detectors/signature_clustering.py` (lines 26-26)
### Fingerprint 343581091067772930 [STRING_LITERAL]

Preview: `( " \\ " ,`

- `code_patterns/detectors/ast_structure.py` (lines 75-75)
- `code_patterns/detectors/boilerplate.py` (lines 43-43)
- `code_patterns/detectors/boilerplate.py` (lines 50-50)
- `code_patterns/detectors/signature_clustering.py` (lines 26-26)
- `code_patterns/detectors/snippet_clones.py` (lines 164-164)
### Fingerprint 450659732937504568 [STRING_LITERAL]

Preview: `, " / " )`

- `code_patterns/detectors/ast_structure.py` (lines 75-75)
- `code_patterns/detectors/boilerplate.py` (lines 43-43)
- `code_patterns/detectors/boilerplate.py` (lines 50-50)
- `code_patterns/detectors/signature_clustering.py` (lines 26-26)
- `code_patterns/detectors/snippet_clones.py` (lines 164-164)
### Fingerprint 1026306699017737386 [STRING_LITERAL]

Preview: `rglob ( " *.py "`

- `code_patterns/detectors/boilerplate.py` (lines 35-35)
- `code_patterns/detectors/snippet_clones.py` (lines 155-155)
### TYPE_ANNOTATION

### Fingerprint 70970820174334955 [TYPE_ANNOTATION]

Preview: `str , int , int`

- `code_patterns/detectors/snippet_clones.py` (lines 27-27)
- `code_patterns/detectors/snippet_clones.py` (lines 29-29)
- `code_patterns/detectors/snippet_clones.py` (lines 89-89)
- `code_patterns/detectors/snippet_clones.py` (lines 156-156)
- `code_patterns/detectors/snippet_clones.py` (lines 157-157)
- `code_patterns/models.py` (lines 93-93)
