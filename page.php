<?php
/**
 * Pages. Pages created by the theme carry their own full layout in the content;
 * any page you add yourself gets a standard header band and text column.
 *
 * @package Vertex_Freight
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();
while ( have_posts() ) :
	the_post();
	if ( get_post_meta( get_the_ID(), '_vf_managed', true ) ) :
		the_content();
	else :
		?>
		<section class="page-hero"><div class="wrap"><h1><?php the_title(); ?></h1></div></section>
		<section class="entry"><div class="wrap"><div class="prose"><?php the_content(); ?></div></div></section>
		<?php
	endif;
endwhile;
get_footer();
