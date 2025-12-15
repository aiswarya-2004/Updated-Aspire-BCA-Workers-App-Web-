/*
SQLyog Community v13.1.6 (64 bit)
MySQL - 5.7.9 : Database - freelancer_app_aspire
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`freelancer_app_aspire` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `freelancer_app_aspire`;

/*Table structure for table `availablelocation` */

DROP TABLE IF EXISTS `availablelocation`;

CREATE TABLE `availablelocation` (
  `location_id` int(11) NOT NULL AUTO_INCREMENT,
  `serviceprovider_id` int(11) DEFAULT NULL,
  `latitude` varchar(100) DEFAULT NULL,
  `longitude` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`location_id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=latin1;

/*Data for the table `availablelocation` */

insert  into `availablelocation`(`location_id`,`serviceprovider_id`,`latitude`,`longitude`) values 
(12,2,'9.987285777537027','76.28382582537843');

/*Table structure for table `chat` */

DROP TABLE IF EXISTS `chat`;

CREATE TABLE `chat` (
  `chat_id` int(11) NOT NULL AUTO_INCREMENT,
  `sender_id` int(11) DEFAULT NULL,
  `sender_type` varchar(100) DEFAULT NULL,
  `receiver_id` int(11) DEFAULT NULL,
  `receiver_type` varchar(100) DEFAULT NULL,
  `message` varchar(30) DEFAULT NULL,
  `date_time` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`chat_id`)
) ENGINE=MyISAM AUTO_INCREMENT=22 DEFAULT CHARSET=latin1;

/*Data for the table `chat` */

insert  into `chat`(`chat_id`,`sender_id`,`sender_type`,`receiver_id`,`receiver_type`,`message`,`date_time`) values 
(7,1,'user',2,'worker','daa','2023-11-25 13:15:56'),
(6,1,'user',2,'worker','hi lijomon','2023-11-25 12:27:58'),
(5,2,'worker',1,'user','hlo','2023-11-25 12:20:19'),
(8,1,'user',2,'worker','da','2023-11-25 13:16:16'),
(9,1,'user',2,'worker','da','2023-11-25 13:17:44'),
(10,1,'user',2,'worker','hoi','2023-11-25 13:19:03'),
(11,1,'user',2,'worker','zsdfdzf','2023-11-25 13:21:25'),
(12,1,'user',2,'worker','zsdfdzf','2023-11-25 13:21:52'),
(13,1,'user',2,'worker','sertewe','2023-11-25 13:21:57'),
(14,2,'worker',1,'user','hlo','2023-11-25 13:24:37'),
(15,1,'user',2,'worker','hey','2023-11-25 13:25:08'),
(16,2,'worker',1,'user','hlo','2023-11-25 13:26:09'),
(17,2,'worker',1,'user','ronald','2023-11-25 13:28:55'),
(18,1,'user',2,'worker','ronald','2023-11-25 13:36:12'),
(19,2,'worker',1,'user','hi liya','2023-11-25 13:39:32'),
(20,2,'worker',1,'user','iam liya','2023-11-25 13:41:05'),
(21,1,'user',2,'worker','okk iam liya','2023-11-25 13:43:01');

/*Table structure for table `complaint` */

DROP TABLE IF EXISTS `complaint`;

CREATE TABLE `complaint` (
  `complaint_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `complaint` varchar(100) DEFAULT NULL,
  `reply` varchar(100) DEFAULT NULL,
  `date` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`complaint_id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=latin1;

/*Data for the table `complaint` */

insert  into `complaint`(`complaint_id`,`user_id`,`complaint`,`reply`,`date`) values 
(21,1,'there is a problem','what?','2023-11-25');

/*Table structure for table `images` */

DROP TABLE IF EXISTS `images`;

CREATE TABLE `images` (
  `image_id` int(11) NOT NULL AUTO_INCREMENT,
  `job_id` int(11) DEFAULT NULL,
  `image` varchar(500) DEFAULT NULL,
  PRIMARY KEY (`image_id`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=latin1;

/*Data for the table `images` */

insert  into `images`(`image_id`,`job_id`,`image`) values 
(15,8,'static/826a55a7-38c1-41ad-be66-67e63e280693WIN_20221228_13_31_10_Pro.jpg'),
(17,12,'static/8c0649c5-3abb-437d-92dd-761e11757977WIN_20221228_13_27_49_Pro.jpg');

/*Table structure for table `job` */

DROP TABLE IF EXISTS `job`;

CREATE TABLE `job` (
  `job_id` int(11) NOT NULL AUTO_INCREMENT,
  `serviceprovider_id` int(11) DEFAULT NULL,
  `job` varchar(100) DEFAULT NULL,
  `details` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`job_id`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=latin1;

/*Data for the table `job` */

insert  into `job`(`job_id`,`serviceprovider_id`,`job`,`details`) values 
(8,2,'Painting','spray'),
(9,2,'Drawing','Water Colour'),
(11,2,'Daily Wager','Daily Work'),
(12,2,'Drawing','sketch pen');

/*Table structure for table `login` */

DROP TABLE IF EXISTS `login`;

CREATE TABLE `login` (
  `login_id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(100) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  `user_type` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`login_id`)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=latin1;

/*Data for the table `login` */

insert  into `login`(`login_id`,`username`,`password`,`user_type`) values 
(1,'admin','admin','admin'),
(19,'liya','liya','user'),
(28,'lijo','lijo','service');

/*Table structure for table `rating` */

DROP TABLE IF EXISTS `rating`;

CREATE TABLE `rating` (
  `rating_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `job_id` int(11) DEFAULT NULL,
  `rating` varchar(30) DEFAULT NULL,
  `date` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`rating_id`)
) ENGINE=MyISAM AUTO_INCREMENT=24 DEFAULT CHARSET=latin1;

/*Data for the table `rating` */

insert  into `rating`(`rating_id`,`user_id`,`job_id`,`rating`,`date`) values 
(23,1,12,'5','2023-11-25 12:26:50'),
(22,1,11,'4','2023-11-25 12:04:18'),
(21,1,9,'2','2023-11-25 12:03:38'),
(20,1,8,'3','2023-11-25 12:01:48');

/*Table structure for table `remunration` */

DROP TABLE IF EXISTS `remunration`;

CREATE TABLE `remunration` (
  `remunration_id` int(11) NOT NULL AUTO_INCREMENT,
  `job_id` int(11) DEFAULT NULL,
  `serviceprovider_id` int(11) DEFAULT NULL,
  `amount` varchar(100) DEFAULT NULL,
  `date` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`remunration_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `remunration` */

/*Table structure for table `request` */

DROP TABLE IF EXISTS `request`;

CREATE TABLE `request` (
  `request_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `serviceprovider_id` int(11) DEFAULT NULL,
  `request` varchar(35) DEFAULT NULL,
  `date` varchar(35) DEFAULT NULL,
  `status` varchar(35) DEFAULT NULL,
  PRIMARY KEY (`request_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `request` */

insert  into `request`(`request_id`,`user_id`,`serviceprovider_id`,`request`,`date`,`status`) values 
(1,1,2,'i have a request','2023-11-25 12:15:53','Pending'),
(2,1,2,'drawing request','2023-11-25 12:16:39','Rejected'),
(3,1,2,'daily wager request','2023-11-25 12:16:58','Accepted');

/*Table structure for table `serviceprovider` */

DROP TABLE IF EXISTS `serviceprovider`;

CREATE TABLE `serviceprovider` (
  `serviceprovider_id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) DEFAULT NULL,
  `firstname` varchar(100) DEFAULT NULL,
  `lastname` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`serviceprovider_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `serviceprovider` */

insert  into `serviceprovider`(`serviceprovider_id`,`login_id`,`firstname`,`lastname`,`place`,`phone`,`email`) values 
(2,28,'Lijo','Antony','Kollam','9465732456','lijo@gmail.com');

/*Table structure for table `user` */

DROP TABLE IF EXISTS `user`;

CREATE TABLE `user` (
  `user_id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) DEFAULT NULL,
  `firstname` varchar(100) DEFAULT NULL,
  `lastname` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `user` */

insert  into `user`(`user_id`,`login_id`,`firstname`,`lastname`,`place`,`phone`,`email`) values 
(1,19,'Liya','Antony','Thrissur','9546233544','liya@gmail.coom');

/*Table structure for table `workhours` */

DROP TABLE IF EXISTS `workhours`;

CREATE TABLE `workhours` (
  `whour_id` int(11) NOT NULL AUTO_INCREMENT,
  `job_id` int(11) DEFAULT NULL,
  `ftime` varchar(100) DEFAULT NULL,
  `ttime` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`whour_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `workhours` */

insert  into `workhours`(`whour_id`,`job_id`,`ftime`,`ttime`) values 
(1,8,'2023-11-25T11:45','2023-11-29T11:45');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
