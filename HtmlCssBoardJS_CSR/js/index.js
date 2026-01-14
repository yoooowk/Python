//CSR은 JS를 이용하여 웹문서의 dom요소를 생성하여 그려내는 방식
//js스크립트를 HEAD영역에 연결했다면 아직 BODY요소가 만덜어지기 전임
//그럼 데이터가 있어도 tr, td요소를 추가 할수 없음
//그래서 body요소의 load가 완료되면 발동하는 이벤트에 반응하는 함수를 미리 등록
function loaded(){
    // JS를 이용하여 서버 DB에서 게시글 데이터들 모두 가져오기 요청 -ajax기술 사용
    //서버에서 응답하는 값이 여러개임. 그래서 응답 문자열을 json표기법을 많이 사용함*************************************************
    //우선 백엔드에서 데이터를 불러오는 연습이해 가짜 응답용 boardlist.json파일 만들어 실습

    //js에서 HTTP요청 작업은 xmlhttprequest라는 객체를 생성하여 해야함, 좀 불편함
    //그래서 fetch() 내장라이브러리 사용. axios()외부 라이브러리도 매우 많이 사용함
    //이 작업은 서버환경에서만 가능(dothome or liveserver)
    //[경로주의]이 js는 여기서 실행되는 것이 아니라 <script>태그로 연결된 html에서 실행됨
    //즉, js파일 위치와 상관없이 index.html이 있는 위치를 기준으로 경로를 잡아야함
    // fetch('./backend/boardList.json')
    // .then(function(response){
    //     return response.text();
    // })
    // .then(function(text){
    //     alert(text);
    // })

    //응답받은json파일을 js의 객체로 만들어서 멤버속성값들을 사용하는 것임, 즉, json분석(parsing)
    //fetch()의 기능안에 이미 json을 분석하여 js용 객체로 주는 기능이 존재함
    // fetch('./backend/boardList.json')
    fetch('./backend/boardList.php')

    .then(function(response){
        return response.json();  //json string --> JS object 
    })
    .then(function(json){
        //객체로 잘 되었는지 확인
        // alert(json.status+"\n"+json.response_message+"\n"+json.total_size);

        //js로 화면에 필요한 데이터들을 그려내기
        //1)제목영역에  [총게시글수: 1] 표시하기
        var p= document.querySelectorAll('.board_title p')[0];
        p.innerHTML= `자유롭게 게시글을 작성하며 이야기를 나누세요.[총 게시글 수 : ${json.total_size}]`;

        //2)반복문으로 게시글 리스트 개수만ㅁ큼 table의 자식요소로 tr, td추가하기
        // for(var i=0; i<json.total_size; i++){
        //     var row= json.data[i];
        // }

        //위 반복문을 더 간결하게 해주는 for ...of..[파이썬의 for in 과 비슷]
        for(row of json.data){
            var s='';
            s +='<tr>';
            s +=`<td class="col_no">${row.no}</td>`;
            s +=`<td class="col_title"><a href="./board/view.html?no=${row.no}">${row.title}</a></td>`;
            s +=`<td class="col_writer">${row.name}</td>`;
            s +=`<td class="col_date">${row.date}</td>`;
            s +=`<td class="col_hits">${row.hits}</td>`;
            s +='</tr>';

            //js로 만든 테이블의 한줄 tr요소를 table요소의 자식으로 추가
            document.querySelectorAll('.board_list')[0].innerHTML += s;
            

        }//for...
    })




}//loaded function.......
