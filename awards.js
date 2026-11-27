/* 첫 탭 "올해의 작품"에 올릴 내용.
   work 에는 작품의 한국 제목(작품 탭에 보이는 그대로)을, actor 에는 배우 이름을 적는다.
   비워 두면 "선정 예정" 자리로 표시된다. note 는 한 줄 선정 이유(선택). */
window.__AWARDS = {
  "2026": {
    picks: [
      { label: "올해의 작품", work: "", note: "" },
      { label: "올해의 배우", actor: "", note: "" },
      { label: "올해의 독점작", work: "", note: "" }
    ],
    platforms: {
      "U-NEXT":      { work: "", note: "" },
      "Lemino":      { work: "", note: "" },
      "Netflix":     { work: "", note: "" },
      "Prime Video": { work: "", note: "" },
      "Disney+":     { work: "", note: "" },
      "Hulu":        { work: "", note: "" },
      "FOD":         { work: "", note: "" },
      "TELASA":      { work: "", note: "" },
      "ABEMA":       { work: "", note: "" }
    }
  },
  "2025": {
    picks: [
      { label: "올해의 작품", work: "", note: "" },
      { label: "올해의 배우", actor: "", note: "" },
      { label: "올해의 독점작", work: "", note: "" }
    ],
    platforms: {}
  }
};
