<?php
/**
 * 404 page.
 *
 * @package Vertex_Freight
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();
?>
<section class="page-hero"><div class="wrap">
	<h1><?php esc_html_e( "We couldn't find that page", 'vertex-freight' ); ?></h1>
	<p class="lead"><?php printf( esc_html__( 'The page may have moved. Try one of these instead, or call us on %s.', 'vertex-freight' ), esc_html( VF_PHONE ) ); ?></p>
	<div class="btn-row">
		<a class="btn btn-primary" href="<?php echo esc_url( home_url( '/' ) ); ?>"><?php esc_html_e( 'Go to the home page', 'vertex-freight' ); ?></a>
		<a class="btn btn-ghost" href="<?php echo esc_url( vf_url( 'services' ) ); ?>"><?php esc_html_e( 'See our services', 'vertex-freight' ); ?></a>
	</div>
</div></section>
<?php
get_footer();
