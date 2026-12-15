'use strict';
 
var gulp = require('gulp');
var sass =  require('gulp-sass')(require('sass'));
var concat = require('gulp-concat');
 
gulp.task('sass', function () {
  return gulp.src('./sass/**/*.scss')
    .pipe(sass.sync().on('error', sass.logError))
    .pipe(gulp.dest('./css'));
});

gulp.task('concat', function () {
  return gulp.src('./js/**/*.js')
    .pipe(concat("all.js"))
    .pipe(gulp.dest('.'));
});
 
gulp.task('sass:watch', function () {
  gulp.watch('./sass/**/*.scss', ['sass']);
});
