window.onload = function () {
  parent = $(".edit").parents();
  parent.find(".edit,.delete,.delete-teacher,.delete-student,.cancel").hide();
  $("#subRow, #subRow2").css("display", "none");

  // $('#formStudent').submit(function(){
  //   imagename= $('#formFile').val();
  //    firstName=$('#firstName').val();
  //    lastName= $('#lastName').val();
  //    middleName= $('#middleName').val();
  //    email= $('#email').val();
  //    dob= $('#dob').val();
  //    gender= $('input[name="radioDefault1"]:checked').val();
  //    phoneNumber= $('#phoneNumber').val();
  //    sto= $('#sto option:selected').text();
  //    address= $('#address').val();
  //    local= $('#local').val();
  //    nextOfKin= $('#nextOfKin').val();
  //    score= $('#score').val();

  //   $.ajax({
  //         url:'/form',
  //         type:'POST',
  //         dataType:'json',
  //         data: JSON.stringify({
  // imagename: imagename,
  //     firstName :firstName,
  //     lastName :lastName,
  //     middleName: middleName,
  //     email :email,
  //     dob:dob,
  //     phoneNumber:phoneNumber,
  //     sto:sto,
  //     gender:gender,
  //     address:address,
  //     local :local,
  //     nextOfKin:nextOfKin,
  //     score:score

  // }),
  //     contentType:'application/json; charset=UTF-8',
  //     success:function(data){
  //         location.href = '/details';
  //     },
  //     error:function(err){
  //         console.log(err);

  //     },

  // })
  // })

  $(".action").click(function () {
    let parent = $(this).parents("tr");
    parent.find(".edit,.delete,.delete-teacher,.delete-student,.cancel").show();
    parent.find(".action").hide();
  });

  $(".cancel").click(function (e) {
    e.preventDefault()
    window.location.href=window.location.pathname;
  });

  // delete teacher
  $(".delete-teacher").click(function () {
    let teacher_id = $(this).attr("id");

    $.ajax({
      url: "/tee/deleteTeacher/" + teacher_id,
      type: "POST",
      success: function () {
        window.location.href = "/tee";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

  $(".delete-student").click(function () {
    let student_id = $(this).attr("id");

    $.ajax({
      url: "/allstudent/deleteStudent/" + student_id,
      type: "POST",
      success: function () {
        window.location.href = "/allstudent";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

 

  var xValues = ["Male", "Female"];
  var chartElement = document.getElementById("myChart");
  var yValues = chartElement
    ? [
        Number(chartElement.dataset.male),
        Number(chartElement.dataset.female),
      ]
    : [0, 0];
  var barColors = ["#e9ff1f", "#00aba9"];

  new Chart("myChart", {
    type: "doughnut",
    data: {
      labels: xValues,
      datasets: [
        {
          backgroundColor: barColors,
          data: yValues,
        },
      ],
    },
    options: {
      title: {
        display: true,
        text: "World Wide Wine Production 2018",
      },
    },
  });

  //  subject

  $(document).on("click", ".addSub", function (e) {
    e.preventDefault();
    if ($("#subRow").length) {
      $("#subRow").css("display", "table-row");
    }
  });

  $(".save1").click(function () {
    ajax({
      url: "/subject&grade",
      type: "POST",
      datatype: "json",
      data: JSON.stringify({
        full_name: "full_name",
        abbr: "abbr",
      }),
      contentType: "application/json; charset=UTF-8",
      success: function (data) {
        location.href = "/";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

  // delete subject
  $(".delete-subject").click(function () {
    let subject_id = $(this).attr("id");

    $.ajax({
      url: "/subject&grade/deleteSubject/" + subject_id,
      type: "POST",
      success: function () {
        window.location.href = "/subject&grade";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

  // delete grade
  $(".delete-grade").click(function () {
    let grade_id = $(this).attr("id");

    $.ajax({
      url: "/subject&grade/deleteGrade/" + grade_id,
      type: "POST",
      success: function () {
        window.location.href = "/subject&grade";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

  // grade
  $(document).on("click", ".addgrade", function (e) {
    e.preventDefault();
    if ($("#subRow2").length) {
      $("#subRow2").css("display", "table-row");
    }
  });

  $(".save2").click(function () {
    ajax({
      url: "/subject&grade",
      type: "POST",
      datatype: "json",
      data: JSON.stringify({
        grade: "grade",
        min_mark: "min_mark",
        max_mark: "max_mark",
        interpretation: "interpretation",
      }),
      contentType: "application/json; charset=UTF-8",
      success: function (data) {
        location.href = "/subject&grade";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

  // delete grade
  $(".delete").click(function () {
    let grade_id = $(this).attr("id");

    $.ajax({
      url: "/subject&grade/deletegrade/" + grade_id,
      type: "POST",
      success: function () {
        window.location.href = "/subject&grade";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });


  $(".dropdown-item").click(function (e) {
    e.preventDefault();
    let className = $(this).data("class");

    $.ajax({
      url: "/allStudent",
      type: "POST",
      data: { class: className }, 
      success: function (data) {
       let table = $("#studentTable");
       table.html('')
       .$each(data.students, function (index, student) {
        table.append(
          `<tr>
            <td>${index + 1}</td>
            <td>${student.full_name}</td>
            <td>${student.classroom.class_name || "Unassigned"}</td>
            <td>${student.gender}</td>
            <td>${student.date_admitted}</td>
          </tr>`
        );
       });
      },
      error: function (err) {
        console.log(err);
      }
    });



  })

// class & section

 $(".save1").click(function () {
    ajax({
      url: "/classSection",
      type: "POST",
      datatype: "json",
      data: JSON.stringify({
        section_name: "section_name",
        class_name: "class_name",
      }),
      contentType: "application/json; charset=UTF-8",
      success: function (data) {
        location.href = "/";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

    $(".delete-Class").click(function () {
    let class_id = $(this).attr("id");

    $.ajax({
      url: "/classSection/deleteClass/" + class_id,
      type: "POST",
      success: function () {
        window.location.href = "/classSection";
      },
      error: function (err) {
        console.log(err);
      },
    });
  });

  
};
