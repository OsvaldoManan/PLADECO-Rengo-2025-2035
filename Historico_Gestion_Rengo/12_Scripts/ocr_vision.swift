// OCR en español con el motor de texto de macOS. Uso: ocr_vision img1.png img2.png ...  -> una línea JSON por imagen
import Foundation
import Vision
import ImageIO
for p in CommandLine.arguments.dropFirst() {
  autoreleasepool {
    guard let s = CGImageSourceCreateWithURL(URL(fileURLWithPath:p) as CFURL,nil), let im = CGImageSourceCreateImageAtIndex(s,0,nil) else { print("{\"archivo\":\"\(p)\",\"error\":\"imagen\"}"); return }
    let r = VNRecognizeTextRequest(); r.recognitionLevel = .accurate; r.recognitionLanguages = ["es-ES"]; r.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage:im,options:[:]).perform([r])
    var l:[[String:Any]] = []
    for o in r.results ?? [] { if let c = o.topCandidates(1).first { let b=o.boundingBox
      l.append(["t":c.string,"c":Double(c.confidence),"b":[b.minX,1-b.maxY,b.maxX,1-b.minY]]) } }
    if let d = try? JSONSerialization.data(withJSONObject:["archivo":p,"lineas":l]), let t=String(data:d,encoding:.utf8) { print(t) }
  }
}
